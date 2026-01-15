import getpass
import os
import xml.etree.ElementTree as ET

from loguru import logger


@logger.catch
def create_schedule_xml(app_name: str) -> str:
    task = ET.Element(
        'Task', attrib={'version': '1.2', 'xmlns': 'http://schemas.microsoft.com/windows/2004/02/mit/task'}
    )

    current_user = getpass.getuser()

    logger.info(f'XML schedule user -> {current_user}')
    logger.info(f'App registration name -> {app_name}')

    registration_info = ET.SubElement(task, 'RegistrationInfo')
    ET.SubElement(registration_info, 'Date').text = '2026-01-14T19:07:52.1706939'
    ET.SubElement(registration_info, 'Author').text = current_user
    ET.SubElement(registration_info, 'Description').text = 'Autostartup job for EFT discord rich presence'
    ET.SubElement(registration_info, 'URI').text = f'\\{app_name}'

    triggers = ET.SubElement(task, 'Triggers')
    logon_trigger = ET.SubElement(triggers, 'LogonTrigger')
    ET.SubElement(logon_trigger, 'Enabled').text = 'true'
    ET.SubElement(logon_trigger, 'UserId').text = current_user

    principals = ET.SubElement(task, 'Principals')
    principal = ET.SubElement(principals, 'Principal', attrib={'id': 'Author'})
    ET.SubElement(principal, 'LogonType').text = 'InteractiveToken'
    ET.SubElement(principal, 'RunLevel').text = 'LeastPrivilege'

    settings = ET.SubElement(task, 'Settings')
    ET.SubElement(settings, 'MultipleInstancesPolicy').text = 'IgnoreNew'
    ET.SubElement(settings, 'DisallowStartIfOnBatteries').text = 'false'
    ET.SubElement(settings, 'StopIfGoingOnBatteries').text = 'true'
    ET.SubElement(settings, 'AllowHardTerminate').text = 'true'
    ET.SubElement(settings, 'StartWhenAvailable').text = 'false'
    ET.SubElement(settings, 'RunOnlyIfNetworkAvailable').text = 'false'
    idle_settings = ET.SubElement(settings, 'IdleSettings')
    ET.SubElement(idle_settings, 'StopOnIdleEnd').text = 'true'
    ET.SubElement(idle_settings, 'RestartOnIdle').text = 'false'
    ET.SubElement(settings, 'AllowStartOnDemand').text = 'true'
    ET.SubElement(settings, 'Enabled').text = 'true'
    ET.SubElement(settings, 'Hidden').text = 'false'
    ET.SubElement(settings, 'RunOnlyIfIdle').text = 'false'
    ET.SubElement(settings, 'WakeToRun').text = 'false'
    ET.SubElement(settings, 'ExecutionTimeLimit').text = 'PT0S'
    ET.SubElement(settings, 'Priority').text = '7'
    restart_on_failure = ET.SubElement(settings, 'RestartOnFailure')
    ET.SubElement(restart_on_failure, 'Interval').text = 'PT1M'
    ET.SubElement(restart_on_failure, 'Count').text = '3'

    app_path = fr'{os.getcwd()}\EFTDRP.exe'
    logger.info(f'App path -> {app_path}')
    actions = ET.SubElement(task, 'Actions', attrib={'Context': 'Author'})
    exec_elem = ET.SubElement(actions, 'Exec')
    ET.SubElement(exec_elem, 'Command').text = app_path
    ET.SubElement(exec_elem, 'WorkingDirectory').text = os.getcwd()

    tree = ET.ElementTree(task)
    xml_name = 'task.xml'
    tree.write('task.xml', encoding='utf-16', xml_declaration=True)
    logger.info('Xml task description created')
    return xml_name
