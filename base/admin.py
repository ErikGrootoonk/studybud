from django.contrib import admin

# Register your models here.
from .models import Room, Topic, Message

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'updated', 'created')
@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('name',)
@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('user', 'room', 'updated', 'created')


