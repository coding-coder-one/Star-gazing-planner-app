import flet as ft
import requests

spots = {"reset location options": "", "brisbane city": "brisbane city is a bortle  8/9, i would recommend a darker sky but the best objects to veiw from here are the planets and moon", "moogerah dam": "moogerah dam is a bortle 3/4, the zenith is exeptionally dark and well suited for distand galaxies and nebuale but there is a large light dome from brisbane city in the north", "stanthorpe": "stanthorpe is a amazing stargazing spot but it depends on where in or around it you set up. Inner town is a bortle 4/5 which is ok for astronomy but i would trcommend travelling only 30 minutes out of town to a bortle 2 where the milky way on a moonless night can cast faint shadows", "proston": "proston is a tiny town which is exeptionally dark and crisp with the inner town bing a bortle 3 which is amazing for all targets but i recommend 15 minutes out of town where it is a bortle 1. You can then see the absolute most detail there with your telescope or naked eye","wurrumbungles": "the wurrumbungles is the best spot in australia for stargazing having the siding spring obsevatroy and milroy obseravtroy. It is a bortle 1 and has many amazing night shows, i would recommend milroy obseravtory with donna the astronomer and her 40 inch telescope", "lake maroon": "lake maroon is an amazing bortle 3 spot only an hour ish from brisbane. distant galaxies are nebuale can be seen here and its best ot come in milky way season to see the amazing milky way core", "bribie island": "Bribie island is a bortle 4 zone which is still impressive on a new moon .I recommend bright deep sky targets like the orion and carina nebulae"}
telescope = {"reset telescope options": "", "refractor": "refractors are great for planetray and lunar veiwing aswell as bright deep sky objects and never rquires collimation but limited in appeture", "dobsonian": "dobsonians are amazing for dim deepsky objects aswell as planetary details but it is big and requires plenty of space for transport but requires collimation every astronomy session", "shmidt cassigrain": "shmidt cassigrains are amazing for both deep sky and planetary veiwing and it rarely requries collimation", "maksutov cassigrain": "maksutov cassigrains are exeptional for planetary veiwing but gets expensive the higher the appeture and is front heavy", "smart telescope": "smart telescopes dont have an eyepeice but can take great photos of space objects for you to see on your phone", "newtonian": "Newtonians are great for deep sky objects but requires frequint collomation"}
def main(page: ft.Page):
 page.bgcolor ="black"
 page.horizontal_alignment = "start"
 page.padding = 25 
 page.add (ft.Text("stargazing trip planner", color = "cyan", size = 90, weight = ft.FontWeight.BOLD))
 def telescope_stuff(a):
  bortle_text.value = telescope[bortle_slider.value]
  page.update()
 bortle_slider = ft.Dropdown(label = "pick your telescope you will use", on_select = telescope_stuff, options = [ft.dropdown.Option("reset telescope options"),ft.dropdown.Option("refractor"), ft.dropdown.Option("dobsonian"), ft.dropdown.Option("shmidt cassigrain"), ft.dropdown.Option("maksutov cassigrain"), ft.dropdown.Option("smart telescope"), ft.dropdown.Option("newtonian")])
 sky_Text = ft.Text(color = "white", size = 16) 
 bortle_text = ft.Text (color = "white", size = 16)
 def show_spot(e):
  sky_Text.value = spots[locations.value] 
  page.update()
 locations = ft.Dropdown(label = "choose location for trip", on_select = show_spot, options = [ft.dropdown.Option("brisbane city"),ft.dropdown.Option("reset location options"),ft.dropdown.Option("moogerah dam"),ft.dropdown.Option("stanthorpe"),ft.dropdown.Option("proston"),ft.dropdown.Option("wurrumbungles"),ft.dropdown.Option("lake maroon"),ft.dropdown.Option("bribie island")])
 checkbox_variable = ft.Row([ft.Checkbox("telescope"), ft.Checkbox("eyepeices"), ft.Checkbox("filters"), ft.Checkbox("focal reducer"), ft.Checkbox("finderscope"), ft.Checkbox("battery"), ft.Checkbox("cables"), ft.Checkbox("counter weights")], wrap = True)
 page.add (ft.Row([ft.Column([sky_Text, bortle_text, locations, checkbox_variable, bortle_slider], width = 400), [place_box, text_box], ft.Image(src = "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/43/ESO-VLT-Laser-phot-33a-07.jpg/960px-ESO-VLT-Laser-phot-33a-07.jpg?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=thumbnail", width = 600, border_radius = 20 )]))
 def colour_changer(b):
  if str(page.bgcolor) == "#660000":
   page.bgcolor = "#111111"
  else:
   page.bgcolor = "#660000"
   page.update()
 button_red = page.add(ft.Button("turn screen red", bgcolor = "red",on_click =colour_changer))
 url = "https://api.open-meteo.com/v1/forecast"
 def weather_function(c)
  weather_url = "https://geocoding-api.https://+
  params_weather = {"name": place_box.value, "count": 1}
  weather_json = requests.get(weather_url, params = params_weather).json()
  answer_1 = weather_json["results"][0]["latitude"]
  answer_2 = weather_json["results"][0]["longitude"]
  params = {"hourly": "cloud_cover", "forecast_days": 14, "timezone": "auto", "latitude": answer_1, "longitude": answer_2}
  request_ask = requests.get(url, params = params).json()
  text_box.value = str(request_ask["hourly"]["cloud_cover"][19:29])
  page.update()
 place_box = ft.TextField("type the place you want to stay here", color = "white", size = 16, on_submit = weather_function)
 text_box = ft.Text("weather will apper here", color = "white", size = 16)
ft.app(main)

