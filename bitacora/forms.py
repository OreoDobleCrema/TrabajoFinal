from django import forms


class ContactoForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    correo = forms.EmailField(label='Tu correo')
    asunto = forms.ChoiceField(choices=[
        ('Consulta', 'Consulta'), ('Sugerencia', 'Sugerencia'), ('Otro', 'Otro'),
    ])
    mensaje = forms.CharField(min_length=10, max_length=4000, widget=forms.Textarea(attrs={'rows': 5}))
    consentimiento = forms.BooleanField(label='He leído y acepto las políticas de privacidad.')
