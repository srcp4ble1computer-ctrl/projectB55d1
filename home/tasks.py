from celery import shared_task

import time

@shared_task
def add (x,y):
    time.sleep(10)
    return x+y


@shared_task
def mul (x,y):
    return x*y


@shared_task
def newfn ():
    print("abc")

# @shared_task
# def newfn():
#     print    



