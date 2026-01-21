"""
HTTP Requests = get, post, put, delete
requests.get() = we ask external system for piece of data and give that to us in the response
.post() = we give the external system some piece of data, in response we want to only know if it was successful
.put() = where we update a piece of data in the external service
.delete() = we want to delete data in the external service

"""
import datetime as t
import requests
import os


# url address
can_check = "https://pixe.la/v1/users/sarabo/graphs/config1.html"
# configuration = terminal bash: python advanced_requests.py


"""                                     User                                """
# create my own token and username
USER_TOKEN = os.environ.get("USER_TOKEN")
USER_NAME = os.environ.get("USER_NAME")
GRAPH_ID = "config1"

PIXELA_ENDPOINT = "https://pixe.la/v1/users"

# Create user (once)
# user_params = {
#     "token": USER_TOKEN,
#     "username": USER_NAME,
#     "agreeTermsOfService": "yes",
#     "notMinor": "yes",
# }

# user_response = requests.post(url=PIXELA_ENDPOINT, json=user_params)
# print(user_response.text)


"""                              Graph                                   """

GRAPH_ENDPOINT = f"{PIXELA_ENDPOINT}/{USER_NAME}/graphs"

# create graph
graph_config = {
    "id": GRAPH_ID,
    "name": "Running Graph",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN": USER_TOKEN
}

# provide the authentication in the header = to avoid token in browser so nobody can see it
# graph_response = requests.post(url=GRAPH_ENDPOINT, json=graph_config, headers=headers)
# print(graph_response.text)


"""                                         Body                                    """

PIXEL_ENDPOINT = f"{PIXELA_ENDPOINT}/{USER_NAME}/graphs/{GRAPH_ID}"

today = t.datetime.now()
today_str = today.strftime("%Y%m%d")

quantity = input("How many kilometers did you run today?: ").replace(",", ".")
pixel_params = {
    "date": today.strftime("%Y%m%d"),
    "quantity": quantity
}


pixel_response = requests.post(url=PIXEL_ENDPOINT, json=pixel_params, headers=headers)
print(pixel_response.text)

# update endpoint
UPDATE_ENDPOINT = f"{PIXELA_ENDPOINT}/{USER_NAME}/graphs/{GRAPH_ID}/{today_str}"

update_params = {
    "quantity": "3.88"
}

# update_response = requests.put(url=UPDATE_ENDPOINT, json=update_params, headers=headers)
# print(update_response.text)


# delete
DELETE_ENDPOINT = f"{PIXELA_ENDPOINT}/{USER_NAME}/graphs/{GRAPH_ID}/{today_str}"

# delete_response = requests.delete(url=DELETE_ENDPOINT, headers=headers)
# print(delete_response.text)
