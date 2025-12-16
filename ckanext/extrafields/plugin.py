import ckan.plugins as plugins
import ckan.plugins.toolkit as toolkit


# import ckanext.extrafields.cli as cli
# import ckanext.extrafields.helpers as helpers
# import ckanext.extrafields.views as views
from ckanext.extrafields.logic import (
     action, auth, validators
)


class ExtrafieldsPlugin(plugins.SingletonPlugin, toolkit.DefaultDatasetForm):
    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.IDatasetForm)

    # plugins.implements(plugins.IAuthFunctions)
    # plugins.implements(plugins.IActions)
    # plugins.implements(plugins.IBlueprint)
    # plugins.implements(plugins.IClick)
    # plugins.implements(plugins.ITemplateHelpers)
    # plugins.implements(plugins.IValidators)

    def _modify_package_schema(self,schema):
        try:
           schema.update({
              'data_type': [toolkit.get_validator('ignore_missing'),
                               toolkit.get_converter('convert_to_extras')],
              'responsible_person': [toolkit.get_validator('ignore_missing'),
                                     toolkit.get_converter('convert_to_extras')],

              'report_executer': [toolkit.get_validator('ignore_missing'),
                                  toolkit.get_converter('convert_to_extras')],
              'report_adresat': [toolkit.get_validator('ignore_missing'),
                                 toolkit.get_converter('convert_to_extras')],
              'report_type': [toolkit.get_validator('ignore_missing'),
                              toolkit.get_converter('convert_to_extras')],
              'report_data_format': [toolkit.get_validator('ignore_missing'),
                              toolkit.get_converter('convert_to_extras')],
              'report_refresh_period': [toolkit.get_validator('ignore_missing'),
                                        toolkit.get_converter('convert_to_extras')],
              'report_category': [toolkit.get_validator('ignore_missing'),
                                  toolkit.get_converter('convert_to_extras')],
              'report_access_level': [toolkit.get_validator('ignore_missing'),
                                      toolkit.get_converter('convert_to_extras')],
             
              'is_data_list': [toolkit.get_validator('ignore_missing'),
                               toolkit.get_converter('convert_to_extras')],
              'is_exploitation_year': [toolkit.get_validator('ignore_missing'),
                                       toolkit.get_converter('convert_to_extras')],
              'is_sector_strategy': [toolkit.get_validator('ignore_missing'),
                                     toolkit.get_converter('convert_to_extras')],
              'is_status': [toolkit.get_validator('ignore_missing'),
                            toolkit.get_converter('convert_to_extras')],

              'dim_representation_method': [toolkit.get_validator('ignore_missing'),
                                            toolkit.get_converter('convert_to_extras')],
              'dim_land_state_date': [toolkit.get_validator('ignore_missing'),
                                      toolkit.get_converter('convert_to_extras')],
              'dim_carthographic_projection': [toolkit.get_validator('ignore_missing'),
                                               toolkit.get_converter('convert_to_extras')],
              'dim_geo_protocol': [toolkit.get_validator('ignore_missing'),
                                   toolkit.get_converter('convert_to_extras')],
              'dim_extra': [toolkit.get_validator('ignore_missing'),
                            toolkit.get_converter('convert_to_extras')],
              'dim_extra_data': [toolkit.get_validator('ignore_missing'),
                                 toolkit.get_converter('convert_to_extras')],
              'dim_coordinate_system': [toolkit.get_validator('ignore_missing'),
                                        toolkit.get_converter('convert_to_extras')],
              'dim_data_format': [toolkit.get_validator('ignore_missing'),
                                  toolkit.get_converter('convert_to_extras')],
              'dim_data_create_date':  [toolkit.get_validator('ignore_missing'),
                                        toolkit.get_converter('convert_to_extras')],
              'dim_access':  [toolkit.get_validator('ignore_missing'),
                              toolkit.get_converter('convert_to_extras')],
              'dim_data_type': [toolkit.get_validator('ignore_missing'),
                                toolkit.get_converter('convert_to_extras')],
              'dim_gis': [toolkit.get_validator('ignore_missing'),
                          toolkit.get_converter('convert_to_extras')], 
              'dim_land_state_status': [toolkit.get_validator('ignore_missing'),
                                        toolkit.get_converter('convert_to_extras')],
              
              'reestr_actual_period': [toolkit.get_validator('ignore_missing'),
                                   toolkit.get_converter('convert_to_extras')],
              'reestr_link_doc': [toolkit.get_validator('ignore_missing'),
                                     toolkit.get_converter('convert_to_extras')],
              'reestr_exist_api': [toolkit.get_validator('ignore_missing'),
                               toolkit.get_converter('convert_to_extras')],
              'reestr_person_contact': [toolkit.get_validator('ignore_missing'),
                               toolkit.get_converter('convert_to_extras')],
              'reestr_access': [toolkit.get_validator('ignore_missing'),
                               toolkit.get_converter('convert_to_extras')]


})
        except Exception:
           {}
        return schema

    def create_package_schema(self):
        schema = super(ExtrafieldsPlugin, self).create_package_schema()
        schema = self._modify_package_schema(schema)
        return schema

    def update_package_schema(self):
        schema = super(ExtrafieldsPlugin, self).update_package_schema()
        schema = self._modify_package_schema(schema)
        return schema

    def show_package_schema(self):
        schema = super(ExtrafieldsPlugin, self).show_package_schema()
        schema.update({
              'data_type': [toolkit.get_converter('convert_from_extras'),
                               toolkit.get_validator('ignore_missing')],
              'responsible_person': [toolkit.get_converter('convert_from_extras'),
                                     toolkit.get_validator('ignore_missing')],
              'report_executer': [toolkit.get_converter('convert_from_extras'),
                                  toolkit.get_validator('ignore_missing')],
              'report_adresat': [toolkit.get_converter('convert_from_extras'),
                                 toolkit.get_validator('ignore_missing')],
              'report_type':  [toolkit.get_converter('convert_from_extras'),
                               toolkit.get_validator('ignore_missing')],
              'report_data_format':  [toolkit.get_converter('convert_from_extras'),
                               toolkit.get_validator('ignore_missing')],
              'report_refresh_period': [toolkit.get_converter('convert_from_extras'),
                                        toolkit.get_validator('ignore_missing')],
              'report_category': [toolkit.get_converter('convert_from_extras'),
                                  toolkit.get_validator('ignore_missing')],
              'report_access_level': [toolkit.get_converter('convert_from_extras'),
                                      toolkit.get_validator('ignore_missing')],
             
              'is_data_list': [toolkit.get_converter('convert_from_extras'),
                               toolkit.get_validator('ignore_missing')],
              'is_exploitation_year': [toolkit.get_converter('convert_from_extras'),
                                       toolkit.get_validator('ignore_missing')],
              'is_sector_strategy': [toolkit.get_converter('convert_from_extras'),
                                     toolkit.get_validator('ignore_missing')],
              'is_status': [toolkit.get_converter('convert_from_extras'),
                            toolkit.get_validator('ignore_missing')],

              'dim_representation_method': [toolkit.get_converter('convert_from_extras'),
                                            toolkit.get_validator('ignore_missing')],
              'dim_land_state_date': [toolkit.get_converter('convert_from_extras'),
                                      toolkit.get_validator('ignore_missing')],
              'dim_carthographic_projection': [toolkit.get_converter('convert_from_extras'),
                                               toolkit.get_validator('ignore_missing')],
              'dim_geo_protocol':  [toolkit.get_converter('convert_from_extras'),
                                    toolkit.get_validator('ignore_missing')],
              'dim_extra': [toolkit.get_converter('convert_from_extras'),
                            toolkit.get_validator('ignore_missing')],
              'dim_extra_data': [toolkit.get_converter('convert_from_extras'),
                                 toolkit.get_validator('ignore_missing')],
              'dim_coordinate_system': [toolkit.get_converter('convert_from_extras'),
                                        toolkit.get_validator('ignore_missing')],
              'dim_data_format': [toolkit.get_converter('convert_from_extras'),
                                  toolkit.get_validator('ignore_missing')],
              'dim_data_create_date': [toolkit.get_converter('convert_from_extras'),
                                       toolkit.get_validator('ignore_missing')],
              'dim_access': [toolkit.get_converter('convert_from_extras'),
                             toolkit.get_validator('ignore_missing')],
              'dim_data_type': [toolkit.get_converter('convert_from_extras'),
                                        toolkit.get_validator('ignore_missing')],
              'dim_gis': [toolkit.get_converter('convert_from_extras'),
                                  toolkit.get_validator('ignore_missing')],
              'dim_land_state_status': [toolkit.get_converter('convert_from_extras'),
                                       toolkit.get_validator('ignore_missing')],
              'dim_org_provider': [toolkit.get_converter('convert_from_extras'),
                             toolkit.get_validator('ignore_missing')],
              'dim_refresh_period': [toolkit.get_converter('convert_from_extras'),
                             toolkit.get_validator('ignore_missing')],
              'dim_accuracy': [toolkit.get_converter('convert_from_extras'),
                                     toolkit.get_validator('ignore_missing')],


              'reestr_actual_period': [toolkit.get_converter('convert_from_extras'),
                                  toolkit.get_validator('ignore_missing')],
              'reestr_link_doc': [toolkit.get_converter('convert_from_extras'),
                                       toolkit.get_validator('ignore_missing')],
              'reestr_exist_api': [toolkit.get_converter('convert_from_extras'),
                             toolkit.get_validator('ignore_missing')],
              'reestr_access': [toolkit.get_converter('convert_from_extras'),
                             toolkit.get_validator('ignore_missing')],
              'reestr_person_contact': [toolkit.get_converter('convert_from_extras'),
                                     toolkit.get_validator('ignore_missing')]
        })
        return schema
    # IConfigurer
    def is_fallback(self):
        return True

    def package_types(self):
        return []

    def update_config(self, config):
        toolkit.add_template_directory(config, "templates")

    
    # IAuthFunctions

    # def get_auth_functions(self):
    #     return auth.get_auth_functions()

    # IActions

    # def get_actions(self):
    #     return action.get_actions()

    # IBlueprint

    # def get_blueprint(self):
    #     return views.get_blueprints()

    # IClick

    # def get_commands(self):
    #     return cli.get_commands()

    # ITemplateHelpers

    # def get_helpers(self):
    #     return helpers.get_helpers()

    # IValidators

class ExtrafieldsFacetPlugin(plugins.SingletonPlugin):
    plugins.implements(plugins.IFacets)
    def organization_facets(self , facets_dict, group_type,facets):
        return facets_dict
    
    def group_facets(self , facets_dict, group_type,facets):
        return facets_dict 
    
    def dataset_facets(self, facets_dict, package_type):
        facets_dict['data_type'] = toolkit._('Тип набора данных') 
        facets_dict['report_type'] = toolkit._('Вид отчета') 
        facets_dict['report_refresh_period'] = toolkit._('Периодичность обновления') 
        facets_dict['report_category'] = toolkit._('Категория отчета') 
        facets_dict['report_format'] = toolkit._('Формат отчета') 
        facets_dict['dim_land_state_status'] = toolkit._('Статус состояния данных') 
        facets_dict['dim_coordinate_system'] = toolkit._('Координатная система') 
        # Return the updated facet dict.
        return facets_dict
    
