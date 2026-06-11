day20-

#send email with python
#take data from user
s_mail =input("Enter sender emal")
s_mail =input("Enter receier emal")
s_subject =input("Enter mail suject")
s_mail =input("Enter mail message")


#server setup

server=smtplib.SMTP("smtp.gmail.com",578)
server.starttls()
server login
server.login(s_mail,"cqnk qaei lqng ogxt")#server pass

mail sent
server.sendmail(s_mail,r_mail,msg)
server.quit( )


#python web scriping


!pip install requests beautifulsoup4 lxml
import requests
from bs4 import BeautifulSoup
#fetch a webpage
url= "https://webscaper.io/"

response=requests.get(url)
print(response.stutus_code)# 200 means http request success

print (response.text[:200])#show html code

#show specific code
#parse html with bs4+lxml

soup=BeautifulSoup(response.text,"lxlm")

# get title
soup.title.string

h2=soup.find_all,("h2")#show h2 inside code
for h in h2:
    print(h.text.strip( ))
