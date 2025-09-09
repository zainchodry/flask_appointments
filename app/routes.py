from flask import Blueprint, request, render_template, redirect, url_for, flash
from . models import *
from . forms import *
from app.extenshions import *
from flask_login import current_user, login_required
from datetime import datetime
import datetime


main = Blueprint("main", __name__)

@main.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == 'provider':
        appointments = Appointment.query.filter_by(provider_id=current_user.id).all()
        availability = Availability.query.filter_by(provider_id=current_user.id).all()
        return render_template("dashboard.html", appointments=appointments, availability=availability)
    else:
        appointments = Appointment.query.filter_by(client_id=current_user.id).all()
        return render_template("dashboard.html", appointments=appointments)
    


@main.route("/add_availability", methods=["POST"])
def add_availability():
    if current_user.role == 'provider':
        flash("Only Provider Can add Availability", "danger")
        return redirect(url_for("main.dashboard"))
    date = datetime.datetime.strptime(request.form["date"], "%Y-%m-%d").date()
    time = datetime.datetime.strptime(request.form["time"], "%H:%M").time()

    avail = Availability(date=date, time=time, provider_id=current_user.id)
    db.session.add(avail)
    db.session.commit()
    flash("Availability added!", "success")
    return redirect(url_for("main.dashboard"))




@main.route("/book/<int:provider_id>", methods=["GET", "POST"])
@login_required
def book(provider_id):
    provider = User.query.get_or_404(provider_id)
    availability = Availability.query.filter_by(provider_id=provider_id).all()

    if request.method == "POST":
        avail_id = request.form["avail_id"]
        slot = Availability.query.get(avail_id)

        appointment = Appointment(
            date=slot.date,
            time=slot.time,
            client_id=current_user.id,
            provider_id=provider.id
        )
        db.session.add(appointment)
        db.session.delete(slot)  # remove slot once booked
        db.session.commit()
        flash("Appointment booked!", "success")
        return redirect(url_for("main.dashboard"))

    return render_template("book.html", provider=provider, availability=availability)



@main.route("/appointments")
@login_required
def appointments():
    providers = User.query.filter_by(role="provider").all()
    return render_template("appointments.html", providers=providers)




@main.route("/index")
def index():
    return render_template("index.html")