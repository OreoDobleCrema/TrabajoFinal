from django import forms


class ContactoForm(forms.Form):
    nombre = forms.CharField(label="Nombre", max_length=100,
                             widget=forms.TextInput(attrs={"autocomplete": "name"}))
    correo = forms.EmailField(label="Correo electrónico", max_length=254,
                              widget=forms.EmailInput(attrs={"autocomplete": "email"}))
    asunto = forms.ChoiceField(choices=[
        ("", "Selecciona un asunto"), ("Consulta sobre un destino", "Consulta sobre un destino"),
        ("Sugerencia para la guía", "Sugerencia para la guía"), ("Otro tema", "Otro tema"),
    ])
    mensaje = forms.CharField(label="Mensaje", max_length=4000, widget=forms.Textarea(attrs={"rows": 5}))
