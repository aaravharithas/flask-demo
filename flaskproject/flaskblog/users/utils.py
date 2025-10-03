from flask import url_for, flash, redirect, request, abort
from flaskblog import current_app
import secrets
import os
from PIL import Image
from flask_mail import Message




def save_picture(form_picture):
    random_hex = secrets.token_hex(8)
    _, file_ext = os.path.splitext(form_picture.filename)
    picture_fn = random_hex + file_ext
    picture_path = os.path.join(current_app.root_path, 'static/profile_pics', picture_fn)
    image_size = (150,150)
    new_image = Image.open(form_picture)
    new_image.thumbnail(image_size)
    new_image.save(picture_path)
    return picture_fn




def send_reset_email(user):
    token = user.get_reset_token()
    print('printing token just for fun: ------------- : ',token)
    msg = Message('Password Reset Request', sender='noreply@demo.com', recipients=[user.email])
    msg.body = f"""To reset your password click the link below: 
{url_for('users.reset_token',token=token,_external=True)}
if request not made by you, ignore this email.
"""
