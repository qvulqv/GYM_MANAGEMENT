
from flask import render_template, request, redirect, session, jsonify
import dao, utils
from GymApp import app, login, admin
from flask_login import login_user, logout_user, current_user

@app.route('/')
def
