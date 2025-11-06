from django import forms
from sensores.models import Motor, Sensor, SensorMotor, DadosSensor

class MotorForm(forms.ModelForm):
    class Meta:
        model = Motor
        fields = ['Marca', 'Modelo', 'Potencia', 'Descricao']
        Labels = {'Marca':'Marca do motor', 'Modelo':'Modelo do motor', 'Potencia':'Potencia do motor', 'Descricao':'Descricao do motor'}

class SensorForm(forms.ModelForm):
    class Meta:
        model = Sensor
        fields = ['Nome', 'Tipo']
        Labels = {'Nome':'Nome do sensor', 'Tipo':'Tipo do sensor'}

class SensorMotorForm(forms.ModelForm):
    class Meta:
        model = SensorMotor
        fields = ['MotorId', 'SensorId']
        Labels = {'MotorId':'Id do motor', 'SensorId':'Id do sensor'}

class DadosSensorForm(forms.ModelForm):
    class Meta:
        model = DadosSensor
        fields = ['DataHora', 'MotorId', 'SensorId', 'Valor']
        Labels = {'DataHora':'Data e hora do envio dos dados', 'MotorId':'Id do motor', 'SensorId':'Id do sensor', 'Valor':'Valor do dado'}