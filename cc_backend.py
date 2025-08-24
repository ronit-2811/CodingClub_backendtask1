import matplotlib.pyplot as plt
class Log:
    def __init__(self,date,time,ip,text):
        self.date=date
        self.time=time
        self.ip=ip
        self.text=text
logs = open("timetable.log")
content = logs.read()
x = content.split("\n")
lines=[]
time1=[]
time2=[]
time3=[]
time4=[]
time5=[]
timetables=[]
postreq=0
getreq=0
back=0
iter=0
timt=0
gen=0
cou=0
sec=0
ec=0
lh=0
id=[]
statuscodespost=[]
statuscodesget=[]
postreq200=0
postreq400=0
postreq404=0
postreq403=0
getreq200=0
getreq400=0
getreq403=0
getreq404=0
years=[]
for i in x[:-1]:
    y = i.split(" ",3)
    lines.append(Log(y[0], y[1], y[2], y[3]))
for line in lines:
    att = line.text.split(" ")
    if "POST" in line.text:
        postreq +=1
        statuscodespost.append(att[2])
        if att[2]=='200':
            postreq200 +=1
        if att[2]=='400':
            postreq400 +=1
        if att[2]=='403':
            postreq403 +=1
        if att[2]=='404':
            postreq404 +=1
        if "/generate" in line.text:
            time1.append(float(att[3][:-3]))
        if "/courses" in line.text:
            time2.append(float(att[3][:-3]))
        if "/sections" in line.text:
            time3.append(float(att[3][:-3]))
        if "/exam_clash" in line.text:
            time4.append(float(att[3][:-3]))
        if "/list_huels" in line.text:
            time5.append(float(att[3][:-3]))
    if "GET" in line.text:
        getreq +=1
        statuscodesget.append(att[2])
        if att[2]=='200':
            getreq200 +=1
        if att[2]=='400':
            getreq400 +=1
        if att[2]=='403':
            getreq403 +=1
        if att[2]=='404':
            getreq404 +=1
        if "/generate" in line.text:
            time1.append(float(att[3][:-3]))
        if "/courses" in line.text:
            time2.append(float(att[3][:-3]))
        if "/sections" in line.text:
            time3.append(float(att[3][:-3]))
        if "/exam_clash" in line.text:
            time4.append(float(att[3][:-3]))
        if "/list_huels" in line.text:
            time5.append(float(att[3][:-3]))
    if "Backtracking" in line.text:
        back +=1
    if "Iterative" in line.text:
        iter +=1
    if "timetables" in line.text:
        timt +=1
        timetables.append(int(att[4]))
    if "/generate" in line.text:
        gen +=1
    if "/courses" in line.text:
        cou +=1
    if "/courses" and "router" in line.text:
        if len(att)>2:
            id.append(att[2])
            years.append(att[2][1:5])
    if "/sections" in line.text:
        sec +=1
    if "/exam_clash" in line.text:
        ec +=1
    if "/list_huels" in line.text:
        lh +=1
print("-----console.log analysis------")
print(f"Total API Requests Logged: {postreq+getreq}")
print(f"No. of POST requests:{postreq}")
print(f"No. of POST requests with status code 200: {postreq200}")
print(f"No. of POST requests with status code 400: {postreq400}")
print(f"No. of POST requests with status code 403: {postreq403}")
print(f"No. of POST requests with status code 404: {postreq404}")
print(f"No. of GET requests: {getreq}")
print(f"No. of GET requests with status code 200: {getreq200}")
print(f"No. of GET requests with status code 400: {getreq400}")
print(f"No. of GET requests with status code 403: {getreq403}")
print(f"No. of GET requests with status code 404: {getreq404}")
print("Endpoint Popularity:")
print(f"---- /sections requests {sec}")
print(f"---- /generate requests {gen}")
print(f"---- /courses requests {cou}")
print(f"---- /exam_clash requests {ec}")
print(f"---- /list_huels requests {lh}")
print("Performance Metrics:")
print(f"Average Time Taken for /sections {sum(time3)/len(time3)}")
print(f"Maximum Time Taken for /sections {max(time3)}")
print(f"Average Time Taken for /generate {sum(time1)/len(time1)}")
print(f"Maximum Time Taken for /generate {max(time1)}")
print(f"Average Time Taken for /courses {sum(time2)/len(time2)}")
print(f"Maximum Time Taken for /courses {max(time2)}")
print(f"Average Time Taken for /exam_clash {sum(time4)/len(time4)}")
print(f"Maximum Time Taken for /exam_clash {max(time4)}")
print(f"Average Time Taken for /list_huels {sum(time5)/len(time5)}")
print(f"Maximum Time Taken for /list_huels {max(time5)}")
print("Users:")
print(f"No. of unique ID: {len(set(id))}")
print("Yearwise Users")
print(f"---2025 {years.count('2025')}")
print(f"---2024 {years.count('2024')}")
print(f"---2023 {years.count('2023')}")
print(f"---2022 {years.count('2022')}")
print("Timetable Generation Insights:")
print(f"Total No. of timetables generated {len(timetables)}")
print("Algorithm Usage:")
print(f"---- Backtracking {back}")
print(f"---- Iterative {iter}")
print(f"Timetables generated on average {sum(timetables)/len(timetables)}")
plt.bar(['Total','200','400','403','404'],[postreq,postreq200,postreq400,postreq403,postreq404])
plt.title('Total API Requests for "POST" & Status Codes')
plt.xlabel('requests')
plt.ylabel('Status Codes')
plt.show()

plt.bar(['Total','200','400','403','404'],[getreq,getreq200,getreq400,getreq403,getreq404])
plt.title('Total API Requests for "GET" & Status Codes')
plt.xlabel('requests')
plt.ylabel('Status Codes')
plt.show()

plt.barh(['/sections','/generate','/course','/exam_clash','/listhuels'],[sec,gen,cou,ec,lh])
plt.title('Endpoint Popularity')
plt.ylabel('endpoints')
plt.xlabel('no. of requests')
plt.show()

plt.bar(['/sections','/generate','/course','/exam_clash','/listhuels'],[max(time3),max(time1),max(time2),max(time4),max(time5)])
plt.title("Average Time Taken")
plt.ylabel('Time')
plt.xlabel("endpoints")
plt.show()

plt.bar(['/sections','/generate','/course','/exam_clash','/listhuels'],[sum(time3)/len(time3),sum(time1)/len(time1),sum(time2)/len(time2),sum(time4)/len(time4),sum(time5)/len(time5)])
plt.title("Maximum Time Taken")
plt.ylabel('Time')
plt.xlabel("endpoints")
plt.show()

plt.pie([years.count('2025'),years.count('2024'),years.count('2023'),years.count('2022')],labels=[2025,2024,2023,2022])
plt.title("Yearwise Users")
plt.show()
