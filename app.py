from flask import Flask, request, render_template_string
import sqlite3

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import io
import base64
import json

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
<title>SMS Smishing Detection Dashboard</title>
<meta http-equiv="refresh" content="5">

<style>
body{
font-family:Arial;
background:#f4f4f4;
padding:20px
}

h1{text-align:center}

.stats{
display:flex;
justify-content:space-around;
margin-bottom:20px
}

.card{
padding:15px;
border-radius:8px;
color:white;
width:25%;
text-align:center;
font-size:18px
}

.safe{background:#28a745}
.suspicious{background:#ffc107;color:black}
.smishing{background:#dc3545}

table{
width:100%;
border-collapse:collapse;
background:transparent;
}

th,td{
padding:10px;
border:1px solid #ddd;
}

th{
background:#333;
color:white;
}

/* ✅ FINAL COLOR FIX */
.SAFE td{
background-color:#c8f7c5 !important;
}

.SUSPICIOUS td{
background-color:#fff3cd !important;
}

.SMISHING td{
background-color:#f8d7da !important;
}

.search-box{
text-align:center;
margin-bottom:20px;
}

input{
padding:8px;
width:40%;
}

button{
padding:8px 12px;
}

img{
max-width:400px;
}
</style>
</head>

<body>

<h1>📡 Real-Time SMS Smishing Detection</h1>

<div class="stats">
<div class="card safe">SAFE<br>{{safe_count}}</div>
<div class="card suspicious">SUSPICIOUS<br>{{suspicious_count}}</div>
<div class="card smishing">SMISHING<br>{{smishing_count}}</div>
</div>

<div class="search-box">
<form method="get">
<input type="text" name="search" placeholder="Search sender or message" value="{{search_query}}">
<button type="submit">Search</button>
</form>
</div>

<h2 style="text-align:center;">📊 Analytics</h2>
<div style="text-align:center">
<img src="data:image/png;base64,{{chart_url}}">
</div>

<br>

<table>
<tr>
<th>Sender</th>
<th>Message</th>
<th>Risk Score</th>
<th>Classification</th>
<th>Timestamp</th>
</tr>

{% for row in messages %}

<tr class="{% if row[3].strip().upper() == 'SAFE' %}SAFE{% elif row[3].strip().upper() == 'SUSPICIOUS' %}SUSPICIOUS{% elif row[3].strip().upper() == 'SMISHING' %}SMISHING{% endif %}">
<td>{{row[0]}}</td>
<td>{{row[1]}}</td>
<td>{{row[2]}}</td>
<td>{{row[3]}}</td>
<td>{{row[4]}}</td>
</tr>

{% endfor %}

</table>

<script>

// Notification permission
if(Notification.permission !== "granted"){
Notification.requestPermission();
}

var smishingMessages = {{ smishing_messages | safe }};
var lastAlertedId = parseInt(localStorage.getItem("lastAlertedId")) || 0;

// Popup container
var popupContainer=document.createElement("div");
popupContainer.style.position="fixed";
popupContainer.style.top="20px";
popupContainer.style.right="20px";
popupContainer.style.width="380px";
popupContainer.style.maxHeight="300px";
popupContainer.style.overflowY="auto";
popupContainer.style.background="red";
popupContainer.style.color="white";
popupContainer.style.padding="15px";
popupContainer.style.borderRadius="10px";
popupContainer.style.boxShadow="0px 0px 15px black";
popupContainer.style.zIndex="9999";
popupContainer.style.display="none";

// Header
var header=document.createElement("div");
header.innerHTML="🚨 SMISHING ALERTS";
header.style.fontWeight="bold";
header.style.marginBottom="10px";

// Close
var closeBtn=document.createElement("span");
closeBtn.innerHTML=" ❌";
closeBtn.style.float="right";
closeBtn.style.cursor="pointer";
closeBtn.onclick=function(){
popupContainer.style.display="none";
};

header.appendChild(closeBtn);
popupContainer.appendChild(header);

// Clear button
var clearBtn=document.createElement("button");
clearBtn.innerHTML="Clear Alerts";
clearBtn.style.width="100%";
clearBtn.style.marginBottom="10px";

popupContainer.appendChild(clearBtn);

// Message list
var messageList=document.createElement("div");
popupContainer.appendChild(messageList);

document.body.appendChild(popupContainer);

// Clear logic
clearBtn.onclick=function(){
messageList.innerHTML="";
popupContainer.style.display="none";
};

// Alerts
smishingMessages.forEach(function(msg){

var id = msg[0];
var message = msg[1];

if(id > lastAlertedId){

// 🔊 SOUND ALERT
var audio = new Audio("https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg");
audio.play().catch(()=>{});

// 🖥 DESKTOP NOTIFICATION
if(Notification.permission === "granted"){
new Notification("🚨 SMISHING ALERT",{
body:message,
icon:"https://cdn-icons-png.flaticon.com/512/565/565547.png"
});
}

// POPUP
var msgDiv=document.createElement("div");
msgDiv.style.borderBottom="1px solid white";
msgDiv.style.padding="6px 0";
msgDiv.innerHTML=message;

messageList.appendChild(msgDiv);
popupContainer.style.display="block";

lastAlertedId=id;
localStorage.setItem("lastAlertedId",lastAlertedId);
}

});

</script>

</body>
</html>
"""

@app.route("/")
def dashboard():

    search_query=request.args.get("search","")

    conn=sqlite3.connect("sms_logs.db")
    cursor=conn.cursor()

    if search_query:
        cursor.execute("""
        SELECT sender,message,risk_score,classification,timestamp
        FROM messages
        WHERE sender LIKE ? OR message LIKE ?
        ORDER BY id DESC
        """,(f"%{search_query}%",f"%{search_query}%"))
    else:
        cursor.execute("""
        SELECT sender,message,risk_score,classification,timestamp
        FROM messages
        ORDER BY id DESC
        """)

    messages=cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM messages WHERE classification='SAFE'")
    safe_count=cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM messages WHERE classification='SUSPICIOUS'")
    suspicious_count=cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM messages WHERE classification='SMISHING'")
    smishing_count=cursor.fetchone()[0]

    cursor.execute("""
    SELECT id,message
    FROM messages
    WHERE classification='SMISHING'
    ORDER BY id ASC
    """)
    smishing_messages=cursor.fetchall()

    conn.close()

    labels=['SAFE','SUSPICIOUS','SMISHING']
    sizes=[safe_count,suspicious_count,smishing_count]

    fig,ax=plt.subplots()

    if sum(sizes)==0:
        ax.text(0.5,0.5,"No Data",ha='center',va='center')
        ax.axis('off')
    else:
        ax.pie(sizes,labels=labels,autopct='%1.1f%%')

    img=io.BytesIO()
    plt.savefig(img,format='png')
    img.seek(0)
    chart_url=base64.b64encode(img.getvalue()).decode()
    plt.close()

    return render_template_string(
        HTML_TEMPLATE,
        messages=messages,
        safe_count=safe_count,
        suspicious_count=suspicious_count,
        smishing_count=smishing_count,
        search_query=search_query,
        chart_url=chart_url,
        smishing_messages=json.dumps(smishing_messages)
    )

if __name__=="__main__":
    app.run(debug=True)
