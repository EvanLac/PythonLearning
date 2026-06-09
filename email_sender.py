# import smtplib
#
# sender = "evanlacroix2004@gmail.com"
# receiver = "sonia.viel.31@gmail.com"
# password = "GamesAreCool1!!"
# subject = "Coding email test :)"
# body = "Hi princess! I codded this and its able to send an email! I love youuuuuuu ❤"
#
# #header
# message = f"""From: Yours truly {sender}
# To: {receiver}
# Subject: {subject}\n
# {body}
# """
#
# server = smtplib.SMTP("smtp.gmail.com", 587)
# server.starttls()
# try:
#     server.login(sender,password)
#     print("Logged in...")
#     server.sendmail(sender,receiver,message)
#     print("Email has been sent")
#
# except smtplib.SMTPAuthenticationError:
#     print("unable to sign in")