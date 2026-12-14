import hashlib

from flask import render_template, request, redirect, session, jsonify
import dao, utils
from GymApp import app, login, admin, db
from flask_login import login_user, logout_user, current_user

from models import User


def get_user_by_id(user_id):
    return User.query.get(user_id)
def add_user(name, username, password, role):
    password = hashlib.md5(password.encode("utf-8")).hexdigest()
    u = User(name=name, username=username, password=password,role=role )
    db.session.add(u)
    db.session.commit()
def