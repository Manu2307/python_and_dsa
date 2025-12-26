"""
Dependency Inversion Principle


High level modules should not depend on the low level modules


"""



class EmailSender:
    def send(self, msg):
        print(f"{msg} by eamil")



class SMS:
    def send(self, msg):
        print(f"{msg} by SMS")




class MessageSender:
    def alert(self, obj, msg):
        obj.send(msg)


e = EmailSender()
s = SMS()
MessageSender().alert(e, "hi, how are you!")