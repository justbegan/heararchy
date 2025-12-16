# -*- coding: utf-8 -*-
from setuptools import setup

setup(
    # If you are changing from the default layout of your extension, you may
    # have to change the message extractors, you can read more about babel
    # message extraction at
    # http://babel.pocoo.org/docs/messages/#extraction-method-mapping-and-configuration
    entry_points='''
        [ckan.plugins]
        extrafields=ckanext.extrafields.plugin:ExtrafieldsPlugin
        extrafields_facet=ckanext.extrafields.plugin:ExtrafieldsFacetPlugin

    '''
)
