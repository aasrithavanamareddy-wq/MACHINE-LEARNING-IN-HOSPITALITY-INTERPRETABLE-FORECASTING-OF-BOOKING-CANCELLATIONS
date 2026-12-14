from django import forms

class BookingForm(forms.Form):
    lead_time = forms.IntegerField(min_value=0, label="Lead Time (Days)")
    stays_in_weekend_nights = forms.IntegerField(min_value=0, label="Weekend Nights")
    stays_in_week_nights = forms.IntegerField(min_value=0, label="Week Nights")
    adults = forms.IntegerField(min_value=1, label="Adults")
    children = forms.IntegerField(min_value=0, label="Children")
    babies = forms.IntegerField(min_value=0, label="Babies")

    country = forms.CharField(max_length=3, label="Country Code (e.g., IND, USA)")

    market_segment = forms.ChoiceField(choices=[
        ("Online TA", "Online Travel Agent"),
        ("Offline TA/TO", "Offline Travel Agent"),
        ("Direct", "Direct Booking")
    ])

    distribution_channel = forms.ChoiceField(choices=[
        ("TA/TO", "Travel Agent/Operator"),
        ("Direct", "Direct"),
        ("Corporate", "Corporate Booking")
    ])

    deposit_type = forms.ChoiceField(choices=[
        ("No Deposit", "No Deposit"),
        ("Non Refund", "Non Refund"),
        ("Refundable", "Refundable")
    ])

    customer_type = forms.ChoiceField(choices=[
        ("Transient","Transient"),
        ("Transient-Party","Transient-Party"),
        ("Contract","Contract")
    ])

    adr = forms.FloatField(min_value=0, label="Average Daily Rate")
    previous_cancellations = forms.IntegerField(min_value=0, label="Previous Cancellations")
    previous_bookings_not_canceled = forms.IntegerField(min_value=0, label="Previous Bookings Not Canceled")
    required_car_parking_spaces = forms.IntegerField(min_value=0, label="Parking Spaces Required")
    total_of_special_requests = forms.IntegerField(min_value=0, label="Total Special Requests")
