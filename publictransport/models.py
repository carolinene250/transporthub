# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    passenger_id = models.IntegerField()
    route_id = models.IntegerField()
    feedback_text = models.TextField()
    rateing = models.IntegerField()
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'feedback'


class HistoricalDataUploads(models.Model):
    uploads_id = models.AutoField(primary_key=True)
    upload_by = models.IntegerField()
    file_name = models.CharField(max_length=255)
    upload_date = models.DateTimeField()
    total_records = models.IntegerField()
    upload_status = models.CharField(max_length=30)

    class Meta:
        managed = False
        db_table = 'historical_data_uploads'


class PassengerProfile(models.Model):
    passenger_id = models.AutoField(primary_key=True)
    email_id = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    gender = models.CharField(max_length=20)
    travel_preference = models.TextField()
    name = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'passenger_profile'


class PassengersCounts(models.Model):
    count_id = models.AutoField(primary_key=True)
    route_id = models.IntegerField()
    schedule_id = models.IntegerField()
    travel_date = models.DateField()
    time_slot = models.TimeField()
    passenger_count = models.IntegerField()
    day_type = models.CharField(max_length=30)
    is_hoilday = models.IntegerField()
    recording_by = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'passengers_counts'


class RouteStops(models.Model):
    route_stop_id = models.AutoField(primary_key=True)
    route_id = models.IntegerField()
    stop_id = models.IntegerField()
    stop_order = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'route_stops'


class Routes(models.Model):
    route_id = models.AutoField(primary_key=True)
    route_name = models.CharField(max_length=100)
    source = models.CharField(max_length=150)
    destination = models.CharField(max_length=150)
    status = models.CharField(max_length=20)
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2,  default=0.00)

    class Meta:
        managed = False
        db_table = 'routes'


class Schedules(models.Model):
    schedule_id = models.AutoField(primary_key=True)
    vehicle_id = models.IntegerField()
    manager_id = models.IntegerField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    operating_day = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'schedules'


class Stops(models.Model):
    stop_id = models.AutoField(primary_key=True)
    stop_name = models.CharField(max_length=150)
    location = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'stops'


class TicketBooking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    passenger_id = models.IntegerField()
    route_id = models.IntegerField()
    schedule_id = models.IntegerField()
    booking_date = models.DateField()
    travel_date = models.DateField()
    number_of_ticket = models.IntegerField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    booking_status = models.CharField(max_length=30)

    class Meta:
        managed = False
        db_table = 'ticket_booking'


class Tickets(models.Model):
    ticket_id = models.AutoField(primary_key=True)
    booking_id = models.IntegerField()
    ticket_number = models.CharField(max_length=50)
    ticket_file = models.CharField(max_length=255)
    issued = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'tickets'


class TransportManager(models.Model):
    manager_id = models.AutoField(primary_key=True)
    manager_name = models.CharField(max_length=100)
    phone = models.IntegerField()
    gender = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'transport_manager'


class Users(models.Model):
    username = models.CharField(primary_key=True, max_length=100)
    password = models.CharField(max_length=255)
    user_type = models.CharField(max_length=9)
    status = models.CharField(max_length=20)

    class Meta:
        managed = False
        db_table = 'users'


class Vehicles(models.Model):
    vehicle_id = models.AutoField(primary_key=True)
    vehicle_number = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=50)
    seating_capacity = models.IntegerField()
    availability = models.CharField(max_length=30)

    class Meta:
        managed = False
        db_table = 'vehicles'
