#Importing the libraries required
from kivy.uix.label import Label
from kivy.app import App
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.button import Button



class Login(Screen):
    #Constructor class
    def __init__(self, **kwargs):
        #Calls the constructor class and gives it the data it needs
        super().__init__(**kwargs)
        #Creating a layout for how I want these boxes to be displayed
        layout1 = BoxLayout(orientation="vertical", spacing=10, padding=25, size_hint_y= None, height = "400dp", pos_hint = {"top":1})
        label1 = Label(text="Welcome to Discover! Please enter your username and password:")
        #Creating a variable to store the username and password
        self.username = TextInput(hint_text="Username")
        self.password = TextInput(hint_text="Password")
        layout1.add_widget(label1)
        layout1.add_widget(self.username)
        layout1.add_widget(self.password)
        self.add_widget(layout1)

        #A second layout variation so that the buttons can be displayed in a different style to the text boxes
        layout2 = BoxLayout(orientation="horizontal", spacing=10, padding = 15, size_hint_y = None, height="100dp")
        #Creating two buttons with text and displaying them
        button1 = Button(text="Login")
        button2 = Button(text="New User? Click here to Sign Up")
        #Gives the login button an action so that when it is pressed it goes to the verify function
        button1.bind(on_press=self.verify_login)
        layout2.add_widget(button1)
        layout2.add_widget(button2)
        self.add_widget(layout2)

    #Checks that the users login matches up, if it does then it sends them to home screen
    def verify_login(self, *args):
        if self.username.text == "12" and self.password.text == "12":
            self.manager.current = "Home"


#Creates a home screen page
class Home(Screen):
    def __init__(self, **kwargs):
        # Calls the constructor class and gives it the data it needs
        super().__init__(**kwargs)



#Class to create the application
class MyApp(App):
    def build(self):
        #Creates the possibility to have multiple screens in the app
        manager = ScreenManager()
        #Adds the created screens to the screen manager
        manager.add_widget(Login(name="login"))
        manager.add_widget(Home(name="Home"))
        return manager


#Runs the application
MyApp().run()