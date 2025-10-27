from django.urls import path
from . import views





urlpatterns = [
       path('', views.home, name='home'),
  
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('feedback/', views.feedback, name='feedback'),

    # ✅ Product URLs
    path('clutch-springs-damper/', views.clutch_springs_damper, name='clutch_springs_damper'),
    path('clutch-rings/', views.clutch_rings, name='clutch_rings'),
    path('clutch-springs-two-wheeler/', views.clutch_springs_two, name='clutch_springs_two'),
    path('tie-rod-end-springs/', views.tie_rod_end_springs, name='tie_rod_end_springs'),
    path('gasket-springs/', views.gasket_springs, name='gasket_springs'),
    path('tiller-springs/', views.tiller_springs, name='tiller_springs'),
    path('rotavator-springs/', views.rotavator_springs, name='rotavator_springs'),
    path('hose-pipe-rings/', views.hose_pipe_rings, name='hose_pipe_rings'),
    path('starter-springs/', views.starter_springs, name='starter_springs'),
    path('shocker-springs/', views.shocker_springs, name='shocker_springs'),
    path('cable-outers/', views.cable_outers, name='cable_outers'),
    path('wire-formings/', views.wire_formings, name='wire_formings'),
    path('piston-rings/', views.piston_rings, name='piston_rings'),
    path('auto-mirror-springs/', views.auto_mirror_springs, name='auto_mirror_springs'),
    path('flat-strip-springs/', views.flat_strip_springs, name='flat_strip_springs'),
    path('dies-springs/', views.dies_springs, name='dies_springs'),
    path('extension-springs/', views.extension_springs, name='extension_springs'),
    path('valve-springs/', views.valve_springs, name='valve_springs'),
    path('value-added-products/', views.value_added_products, name='value_added_products'),


]
