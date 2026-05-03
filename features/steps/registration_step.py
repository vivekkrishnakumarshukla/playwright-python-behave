import time

from behave import *

from Utilities import configReader
from features.pageobjects.RegistrationPage import RegistrationPage


@given(u'I navigate to qa.way2automation.com')
def step_impl(context):
    context.reg = RegistrationPage(context.page)
    context.reg.open(configReader.readConfig("basic info","testsiteurl"))

@when(u'I enter the name as "{name}"')
def step_impl(context,name):
    context.reg.set_name(name)


@then(u'I enter the phone number as "{phonenumber}"')
def step_impl(context,phonenumber):
    context.reg.set_phone_number(phonenumber)


@then(u'I enter the email as "{email}"')
def step_impl(context,email):
    context.reg.set_email(email)


@then(u'I enter the country as "{country}"')
def step_impl(context,country):
    context.reg.set_country(country)


@then(u'I enter the city as "{city}"')
def step_impl(context,city):
    context.reg.set_city(city)


@then(u'I enter the username as "{username}"')
def step_impl(context,username):
    context.reg.set_username(username)


@then(u'I enter the password as "{password}"')
def step_impl(context,password):
    context.reg.set_password(password)


@then(u'I click on the submit button')
def step_impl(context):
    context.reg.submit_form()

    time.sleep(3)
    assert False


