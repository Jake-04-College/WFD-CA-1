from django.db import models

class Salesperson(models.Model):
    firstName = models.CharField(max_length=20)
    lastName = models.CharField(max_length=20)

class Customer(models.Model):
    firstName = models.CharField(max_length=20)
    lastName = models.CharField(max_length=20)
    mobileNumber = models.CharField(max_length=9)
    customerAddress = models.CharField(max_length=50)
    province = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    postalCode = models.CharField(max_length=10)

class Service(models.Model):
    serviceName = models.CharField(max_length=50)
    hourlyRate = models.CharField(max_length=10)

class Parts(models.Model):
    partNumber = models.CharField(max_length=50)
    partDesc = models.CharField(max_length=200)
    purcheasePrice = models.CharField(max_length=10)
    retailPrice = models.CharField(max_length=10)

class PartsUsed(models.Model):
    partID = models.ForeignKey(Parts, on_delete=models.CASCADE)
    serviceTicket = models.ForeignKey(..., on_delete=models.CASCADE)
    numberUsed = models.CharField(max_length=5)
    partPrice = models.CharField(max_length=5)
