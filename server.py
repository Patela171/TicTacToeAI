import logging
import os
import typing
import random
import numpy as np

from flask import Flask
from flask import request
from flask_cors import CORS


def run_server(handlers: typing.Dict):
  app = Flask("JunioTech_TicTacToe")
  cors = CORS(app)
  app.config['CORS_HEADERS'] = 'Content-Type'

  @app.get("/")
  def on_info():
    return "website"

  @app.post("/play")
  def on_getboard():
    print("this??")
    board = request.get_json()['board']
    player = request.get_json()['player']
    print(board)
    return handlers["play"](board, player)

  @app.get("/newpage")
  def newpage():
    return "This is my new page"

  host = "0.0.0.0"
  port = int(os.environ.get("PORT", "8000"))

  logging.getLogger("werkzeug").setLevel(logging.ERROR)

  print(f"\nRunning Battlesnake at http://{host}:{port}")
  app.run(host=host, port=port)
