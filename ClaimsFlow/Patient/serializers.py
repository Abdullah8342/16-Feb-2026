'''
    Patient Serializers.py
'''

from rest_framework import serializers
from .models import Patient


class PatientSerializers(serializers.ModelSerializer):
    '''
        Patient Serializers
    '''
    class Meta:
        '''
            Meta
        '''
        model = Patient
        fields = ['id','user','name','age','gender','email','phone','practice']
