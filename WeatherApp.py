# Create a weather app in python using an API and PyQt5
import sys
import requests
# API Key: 7085d26cadb421bbc3cdfd61707c1762
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):

    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter a city name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel( self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)

        self.initUI()

    def initUI(self):
        # Set the title of the window
        self.setWindowTitle("Weather App")

        # create a QVBoxLayout object
        vbox = QVBoxLayout()

        # add all necessary widgets to the alignment object
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        # complete the alignment
        self.setLayout(vbox)

        # Aligns necessary widgets to center alignment
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        # Explicitly defines the objects name for style updating
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        # Adjusting the style of each widget for style of app
        self.setStyleSheet(""" 
                QLabel, QPushButton{
                    font-family: calibri;
                }
                QLabel#city_label{
                    font-size: 40px;
                    font-style: italic;
                }
                QLineEdit#city_input{
                    font-size: 40px;     
                }
                QPushButton#get_weather_button{
                    font-size: 30px;
                    font-weight: bold;      
                }
                QLabel#temperature_label{
                    font-size: 72px;        
                }
                QLabel#emoji_label{
                    font-size: 100px;
                    font-family: Segoe UI emoji;
                }
                QLabel#description_label{
                    font-size: 50px;
                }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        
        api_key = "7085d26cadb421bbc3cdfd61707c1762"
        city = self.city_input.text() # Gets text from the text box
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}" # URL to API

        # Exception handling
        try:

            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            # If the code is 200, the city was found
            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            
            # exception codes listed below based off of documnentation from the API
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API Key")
                case 403:
                    self.display_error("Access Denied:\nForbiden")
                case 404:
                    self.display_error("Not Found:\nCity not found")
                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response from server")
                case 503:
                    self.display_error("Service Unavailible:\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occured:\n{http_error}")

        # An exception to be thrown when you lose connection to the internet
        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")

        # An exception to be thrown if the request times out
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")

        # An exception to be thrown when there are too many redirects
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too Many Redirects:\nCheck the URL")

        # An exception to be thrown as a last resort
        except requests.exceptions.RequestException as req_error:
           self.display_error(f"Request Error:\n{req_error}")

    # Displays any error caught by the exception handling
    def display_error(self, message):

        # Changes the font size to better fit the app
        self.temperature_label.setStyleSheet("font-size: 30px;")
        # Adds the text to the app
        self.temperature_label.setText(message)
        # Clears out any emoji label on the app currently
        self.emoji_label.clear()
        # Clears out any description label on the app currently
        self.description_label.clear()

    # Displays any and all weather attributes
    def display_weather(self, data):
        
        # Adjusts the font
        self.temperature_label.setStyleSheet("font-size: 75px;")
        # Gets the temperature key from the API in Kelvin
        temperature_kel = data["main"]["temp"]
        # Change temperature in Kelvin to temperature in Farhenheit
        temperature_far = (temperature_kel * 9/5) -  459.67
        # Get the emoji id key from the API
        weather_emoji_id = data["weather"][0]["id"]
        # Get the weather description from the API
        weather_description = data["weather"][0]["description"]

        # Displays the temperature in Farhenheit to the app
        self.temperature_label.setText(f"{temperature_far:.0f}°F")
        # Displays the emoji label to the app
        self.emoji_label.setText(self.get_weather_emoji(weather_emoji_id))
        # Displays the description label to the app
        self.description_label.setText(weather_description)

    # Static method that gets the weather emoji based on a key from the API website
    @staticmethod
    def get_weather_emoji(weather_id):
        
        if weather_id >= 200 and weather_id <= 232:
            return "⛈️"
        elif weather_id >= 300 and weather_id <= 321:
            return "⛅"
        elif weather_id >= 500 and weather_id <= 531:
            return "🌧️"
        elif weather_id >= 600 and weather_id <= 622:
            return "🌨️"
        elif weather_id >= 701 and weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif weather_id >= 801 and weather_id <= 804:
            return "☁️"
        else:
            return " "


if __name__ == "__main__":
    # Creates the application
    app = QApplication(sys.argv)
    # creates the weather app itself
    weather_app = WeatherApp()
    # shows the weather app info
    weather_app.show()
    # makes sure the window responds to necessary input like maximize window, minimize window, and exit the window
    sys.exit(app.exec_())