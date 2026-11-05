#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.5),
    on Thu Nov  5 11:31:58 2026
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.2.5'
expName = 'MEG_PROSP1'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'session': '',
    'ID number': '',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = [1440,900]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s_%s' % (expInfo['ID number'], expInfo['session'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='/home/sam/Documents/GitHub/short-form-experiment/MEG - PROSP Psychopy Task/MEG_PROSP1.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('exp')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units=None,
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = None
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "Initial_code" ---
    # Run 'Begin Experiment' code from Counterb_code
    # Initialize Trials (they will be reinitialized before the 
    # real experiment)
    Ntrial = 1
    
    # Initialize counterbalancing
    # NOTE! I had to change also from Experiment Settings - Data panel
    # the Data field with "ID number". to generate the correct export name
    
    subject_nr = int(expInfo.get('ID number'));
    session_nr =  int(expInfo.get('session'));
    
    # determine conditions for var 1 (i.e., PM list)
    var1_cond = ['intention', 'monitoring']
    # determine conditions for var 2 (i.e., finger for "word" response)
    var2_cond = ['middle finger', 'index finger']
    
    ## Create possible combinations of levels of variable 1 and variable 2.
    combination = [(x,y) for x in var2_cond for y in var1_cond];
    
    tot_levels = len(combination);
    
    
    ## Assign the subject at the appropriate combination of levels
    #  Example with 2 x 2
    #  subject    1 2 3 4 5 6 7 8
    #  balancing  A B C D A B C D
    
    tot_levels = len(combination);
    
    # k can assume tot_levels values (from 0 to tot_levels -1). Can therefore be used to randomise.
    import math;
    # note the -1 it is because index start with 0
    k = subject_nr - (tot_levels*(math.floor(subject_nr/tot_levels))) - 1;
    
    curr_comb = combination[int(k)]
    
    ## Disable Counterbalancing
    # retrieve first element to determine the list
    # WordFinger = curr_comb[0]
    # SecondSession = curr_comb[1]
    
    WordFinger = 'index finger'
    
    if WordFinger == 'index finger':
        NonWordFinger = 'middle finger'
        WordKey='n'
        NonWordKey='m'
    if WordFinger == 'middle finger':
        NonWordFinger ='index finger'
        WordKey='m'
        NonWordKey='n'
    
    ## Disable Monitoring
    #if SecondSession=='intention':
    #    ThirdSession='monitoring'
    #elif SecondSession=='monitoring':
    #    ThirdSession='intention'
    
    # generate session lists
    Sessions = ['Baseline', 'intention']
    # and get current session
    Curr_Session = Sessions[ session_nr-1 ]
    
    # --- Initialize components for Routine "BaseInstr1" ---
    Baseinstr1_t1 = visual.TextStim(win=win, name='Baseinstr1_t1',
        text="Welcome to this experiment!\n\nPlease press 'Space' to continue.",
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    Baseinstr1_key = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "BaseInstr2" ---
    
    # --- Initialize components for Routine "Instructions2" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    text_3 = visual.TextStim(win=win, name='text_3',
        text='',
        font='Arial',
        pos=(0, -0.5), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    Instr2_key = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "Instr3" ---
    text = visual.TextStim(win=win, name='text',
        text='If the word is "Blue", press "Q"\n\nIf the word is "Purple", press "W"\n\nIf the word is "Red", press "E"\n\nPress "Space" to start!',
        font='Arial',
        pos=[0,0], draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    Instr3_key1 = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "Fixation" ---
    Fix_text = visual.TextStim(win=win, name='Fix_text',
        text='+',
        font='Courier New',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    # Run 'Begin Experiment' code from underline_code
    Col=0
    # Run 'Begin Experiment' code from Ntrial_code
    Ntrial_code=1
    
    # --- Initialize components for Routine "trial" ---
    Word_txt = visual.TextStim(win=win, name='Word_txt',
        text='',
        font='Courier New',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='black', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    keyboard_resp = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    underline_poly = visual.Rect(
        win=win, name='underline_poly',
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0, pos=(0, -0.05), draggable=False, anchor='center',
        lineWidth=1,
        colorSpace='rgb', lineColor='white', fillColor='white',
        opacity=1, depth=-2.0, interpolate=True)
    Ntrial_text = visual.TextStim(win=win, name='Ntrial_text',
        text='',
        font='Arial',
        pos=(0.95, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-3.0);
    # Run 'Begin Experiment' code from poly_trig_resp
    poly_resp_col = [0, 1, 0] 
    
    # --- Initialize components for Routine "ISI_post" ---
    ISI_post_txt = visual.TextStim(win=win, name='ISI_post_txt',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    poly_resp = visual.Rect(
        win=win, name='poly_resp',
        width=(0.05, 0.1)[0], height=(0.05, 0.1)[1],
        ori=0, pos=(0, 0), draggable=False, anchor='center',
        lineWidth=1,
        colorSpace='rgb', lineColor='white', fillColor='white',
        opacity=1, depth=-1.0, interpolate=True)
    
    # --- Initialize components for Routine "EndRun" ---
    EndRun_text1 = visual.TextStim(win=win, name='EndRun_text1',
        text='This session has ended',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    EndRun_text2 = visual.TextStim(win=win, name='EndRun_text2',
        text='Wait for instructions from the experimenters.',
        font='Arial',
        pos=(0, -0.5), draggable=False, height=0.08, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "EndExp" ---
    EndExp_text1 = visual.TextStim(win=win, name='EndExp_text1',
        text='The experiment is over.\n',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=0.0);
    EndExp_text2 = visual.TextStim(win=win, name='EndExp_text2',
        text='Thank you for participating!',
        font='Arial',
        pos=(0, -0.5), draggable=False, height=0.1, wrapWidth=None, ori=0, 
        color='white', colorSpace='rgb', opacity=1, 
        languageStyle='LTR',
        depth=-1.0);
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "Initial_code" ---
    # create an object to store info about Routine Initial_code
    Initial_code = data.Routine(
        name='Initial_code',
        components=[],
    )
    Initial_code.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for Initial_code
    Initial_code.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Initial_code.tStart = globalClock.getTime(format='float')
    Initial_code.status = STARTED
    thisExp.addData('Initial_code.started', Initial_code.tStart)
    Initial_code.maxDuration = None
    # keep track of which components have finished
    Initial_codeComponents = Initial_code.components
    for thisComponent in Initial_code.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Initial_code" ---
    thisExp.currentRoutine = Initial_code
    Initial_code.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Initial_code,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Initial_code.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Initial_code.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Initial_code.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Initial_code" ---
    for thisComponent in Initial_code.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Initial_code
    Initial_code.tStop = globalClock.getTime(format='float')
    Initial_code.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Initial_code.stopped', Initial_code.tStop)
    thisExp.nextEntry()
    # the Routine "Initial_code" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "BaseInstr1" ---
    # create an object to store info about Routine BaseInstr1
    BaseInstr1 = data.Routine(
        name='BaseInstr1',
        components=[Baseinstr1_t1, Baseinstr1_key],
    )
    BaseInstr1.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for Baseinstr1_key
    Baseinstr1_key.keys = []
    Baseinstr1_key.rt = []
    _Baseinstr1_key_allKeys = []
    # store start times for BaseInstr1
    BaseInstr1.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    BaseInstr1.tStart = globalClock.getTime(format='float')
    BaseInstr1.status = STARTED
    thisExp.addData('BaseInstr1.started', BaseInstr1.tStart)
    BaseInstr1.maxDuration = None
    # keep track of which components have finished
    BaseInstr1Components = BaseInstr1.components
    for thisComponent in BaseInstr1.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "BaseInstr1" ---
    thisExp.currentRoutine = BaseInstr1
    BaseInstr1.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *Baseinstr1_t1* updates
        
        # if Baseinstr1_t1 is starting this frame...
        if Baseinstr1_t1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Baseinstr1_t1.frameNStart = frameN  # exact frame index
            Baseinstr1_t1.tStart = t  # local t and not account for scr refresh
            Baseinstr1_t1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Baseinstr1_t1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Baseinstr1_t1.started')
            # update status
            Baseinstr1_t1.status = STARTED
            Baseinstr1_t1.setAutoDraw(True)
        
        # if Baseinstr1_t1 is active this frame...
        if Baseinstr1_t1.status == STARTED:
            # update params
            pass
        
        # *Baseinstr1_key* updates
        waitOnFlip = False
        
        # if Baseinstr1_key is starting this frame...
        if Baseinstr1_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Baseinstr1_key.frameNStart = frameN  # exact frame index
            Baseinstr1_key.tStart = t  # local t and not account for scr refresh
            Baseinstr1_key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Baseinstr1_key, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Baseinstr1_key.started')
            # update status
            Baseinstr1_key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(Baseinstr1_key.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(Baseinstr1_key.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if Baseinstr1_key.status == STARTED and not waitOnFlip:
            theseKeys = Baseinstr1_key.getKeys(keyList=['y','n','left','right','space'], ignoreKeys=["escape"], waitRelease=False)
            _Baseinstr1_key_allKeys.extend(theseKeys)
            if len(_Baseinstr1_key_allKeys):
                Baseinstr1_key.keys = _Baseinstr1_key_allKeys[-1].name  # just the last key pressed
                Baseinstr1_key.rt = _Baseinstr1_key_allKeys[-1].rt
                Baseinstr1_key.duration = _Baseinstr1_key_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        # Run 'Each Frame' code from BaseInstr1_run
        if Curr_Session!='Baseline':
            continueRoutine=False
        
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=BaseInstr1,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            BaseInstr1.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if BaseInstr1.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in BaseInstr1.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "BaseInstr1" ---
    for thisComponent in BaseInstr1.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for BaseInstr1
    BaseInstr1.tStop = globalClock.getTime(format='float')
    BaseInstr1.tStopRefresh = tThisFlipGlobal
    thisExp.addData('BaseInstr1.stopped', BaseInstr1.tStop)
    thisExp.nextEntry()
    # the Routine "BaseInstr1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "BaseInstr2" ---
    # create an object to store info about Routine BaseInstr2
    BaseInstr2 = data.Routine(
        name='BaseInstr2',
        components=[],
    )
    BaseInstr2.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for BaseInstr2
    BaseInstr2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    BaseInstr2.tStart = globalClock.getTime(format='float')
    BaseInstr2.status = STARTED
    thisExp.addData('BaseInstr2.started', BaseInstr2.tStart)
    BaseInstr2.maxDuration = None
    # keep track of which components have finished
    BaseInstr2Components = BaseInstr2.components
    for thisComponent in BaseInstr2.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "BaseInstr2" ---
    thisExp.currentRoutine = BaseInstr2
    BaseInstr2.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from BaseInstr2_run
        if Curr_Session!='Baseline':
            continueRoutine=False
        
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=BaseInstr2,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            BaseInstr2.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if BaseInstr2.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in BaseInstr2.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "BaseInstr2" ---
    for thisComponent in BaseInstr2.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for BaseInstr2
    BaseInstr2.tStop = globalClock.getTime(format='float')
    BaseInstr2.tStopRefresh = tThisFlipGlobal
    thisExp.addData('BaseInstr2.stopped', BaseInstr2.tStop)
    thisExp.nextEntry()
    # the Routine "BaseInstr2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instructions2" ---
    # create an object to store info about Routine Instructions2
    Instructions2 = data.Routine(
        name='Instructions2',
        components=[text_2, text_3, Instr2_key],
    )
    Instructions2.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    text_2.setText("For words, press " + str(WordKey) + " with your " + WordFinger + ".\n\nFor non-words, press " +str(NonWordKey) + " with your " + NonWordFinger + ".")
    text_3.setText("Current Session = " + Curr_Session)
    # create starting attributes for Instr2_key
    Instr2_key.keys = []
    Instr2_key.rt = []
    _Instr2_key_allKeys = []
    # store start times for Instructions2
    Instructions2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instructions2.tStart = globalClock.getTime(format='float')
    Instructions2.status = STARTED
    thisExp.addData('Instructions2.started', Instructions2.tStart)
    Instructions2.maxDuration = None
    # keep track of which components have finished
    Instructions2Components = Instructions2.components
    for thisComponent in Instructions2.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instructions2" ---
    thisExp.currentRoutine = Instructions2
    Instructions2.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_2* updates
        
        # if text_2 is starting this frame...
        if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_2.frameNStart = frameN  # exact frame index
            text_2.tStart = t  # local t and not account for scr refresh
            text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_2.started')
            # update status
            text_2.status = STARTED
            text_2.setAutoDraw(True)
        
        # if text_2 is active this frame...
        if text_2.status == STARTED:
            # update params
            pass
        
        # *text_3* updates
        
        # if text_3 is starting this frame...
        if text_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_3.frameNStart = frameN  # exact frame index
            text_3.tStart = t  # local t and not account for scr refresh
            text_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_3.started')
            # update status
            text_3.status = STARTED
            text_3.setAutoDraw(True)
        
        # if text_3 is active this frame...
        if text_3.status == STARTED:
            # update params
            pass
        
        # *Instr2_key* updates
        waitOnFlip = False
        
        # if Instr2_key is starting this frame...
        if Instr2_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Instr2_key.frameNStart = frameN  # exact frame index
            Instr2_key.tStart = t  # local t and not account for scr refresh
            Instr2_key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr2_key, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr2_key.started')
            # update status
            Instr2_key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(Instr2_key.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(Instr2_key.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if Instr2_key.status == STARTED and not waitOnFlip:
            theseKeys = Instr2_key.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _Instr2_key_allKeys.extend(theseKeys)
            if len(_Instr2_key_allKeys):
                Instr2_key.keys = _Instr2_key_allKeys[-1].name  # just the last key pressed
                Instr2_key.rt = _Instr2_key_allKeys[-1].rt
                Instr2_key.duration = _Instr2_key_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instructions2,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Instructions2.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Instructions2.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Instructions2.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instructions2" ---
    for thisComponent in Instructions2.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instructions2
    Instructions2.tStop = globalClock.getTime(format='float')
    Instructions2.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instructions2.stopped', Instructions2.tStop)
    thisExp.nextEntry()
    # the Routine "Instructions2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "Instr3" ---
    # create an object to store info about Routine Instr3
    Instr3 = data.Routine(
        name='Instr3',
        components=[text, Instr3_key1],
    )
    Instr3.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for Instr3_key1
    Instr3_key1.keys = []
    Instr3_key1.rt = []
    _Instr3_key1_allKeys = []
    # store start times for Instr3
    Instr3.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Instr3.tStart = globalClock.getTime(format='float')
    Instr3.status = STARTED
    thisExp.addData('Instr3.started', Instr3.tStart)
    Instr3.maxDuration = None
    # skip Routine Instr3 if its 'Skip if' condition is True
    Instr3.skipped = continueRoutine and not (Curr_Session != 'intention')
    continueRoutine = Instr3.skipped
    # keep track of which components have finished
    Instr3Components = Instr3.components
    for thisComponent in Instr3.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instr3" ---
    thisExp.currentRoutine = Instr3
    Instr3.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text* updates
        
        # if text is starting this frame...
        if text.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            text.frameNStart = frameN  # exact frame index
            text.tStart = t  # local t and not account for scr refresh
            text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text.started')
            # update status
            text.status = STARTED
            text.setAutoDraw(True)
        
        # if text is active this frame...
        if text.status == STARTED:
            # update params
            pass
        
        # *Instr3_key1* updates
        waitOnFlip = False
        
        # if Instr3_key1 is starting this frame...
        if Instr3_key1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Instr3_key1.frameNStart = frameN  # exact frame index
            Instr3_key1.tStart = t  # local t and not account for scr refresh
            Instr3_key1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(Instr3_key1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'Instr3_key1.started')
            # update status
            Instr3_key1.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(Instr3_key1.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(Instr3_key1.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if Instr3_key1.status == STARTED and not waitOnFlip:
            theseKeys = Instr3_key1.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _Instr3_key1_allKeys.extend(theseKeys)
            if len(_Instr3_key1_allKeys):
                Instr3_key1.keys = _Instr3_key1_allKeys[-1].name  # just the last key pressed
                Instr3_key1.rt = _Instr3_key1_allKeys[-1].rt
                Instr3_key1.duration = _Instr3_key1_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Instr3,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Instr3.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Instr3.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Instr3.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instr3" ---
    for thisComponent in Instr3.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Instr3
    Instr3.tStop = globalClock.getTime(format='float')
    Instr3.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Instr3.stopped', Instr3.tStop)
    thisExp.nextEntry()
    # the Routine "Instr3" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_loop = data.TrialHandler2(
        name='trials_loop',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(
        'PM_List_'+Curr_Session+'.xlsx', 
        selection='1:9'
    )
    , 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials_loop)  # add the loop to the experiment
    thisTrials_loop = trials_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrials_loop.rgb)
    if thisTrials_loop != None:
        for paramName in thisTrials_loop:
            globals()[paramName] = thisTrials_loop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrials_loop in trials_loop:
        trials_loop.status = STARTED
        if hasattr(thisTrials_loop, 'status'):
            thisTrials_loop.status = STARTED
        currentLoop = trials_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrials_loop.rgb)
        if thisTrials_loop != None:
            for paramName in thisTrials_loop:
                globals()[paramName] = thisTrials_loop[paramName]
        
        # --- Prepare to start Routine "Fixation" ---
        # create an object to store info about Routine Fixation
        Fixation = data.Routine(
            name='Fixation',
            components=[Fix_text],
        )
        Fixation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from underline_code
        if underline=='yes':
            Col=-1
        else:
            Col=0
        # Run 'Begin Routine' code from CorrectAns_code
        if stimulus_type=='ong' and corr_resp == 'word':
            CorrectAns = WordKey
        elif stimulus_type=='ong' and corr_resp == 'nonword':
            CorrectAns = NonWordKey
        elif stimulus_type=='pmcue':
            CorrectAns = corr_resp
        # store start times for Fixation
        Fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        Fixation.tStart = globalClock.getTime(format='float')
        Fixation.status = STARTED
        thisExp.addData('Fixation.started', Fixation.tStart)
        Fixation.maxDuration = None
        # keep track of which components have finished
        FixationComponents = Fixation.components
        for thisComponent in Fixation.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "Fixation" ---
        thisExp.currentRoutine = Fixation
        Fixation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_loop, 'status') and thisTrials_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *Fix_text* updates
            
            # if Fix_text is starting this frame...
            if Fix_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Fix_text.frameNStart = frameN  # exact frame index
                Fix_text.tStart = t  # local t and not account for scr refresh
                Fix_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Fix_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'Fix_text.started')
                # update status
                Fix_text.status = STARTED
                Fix_text.setAutoDraw(True)
            
            # if Fix_text is active this frame...
            if Fix_text.status == STARTED:
                # update params
                pass
            
            # if Fix_text is stopping this frame...
            if Fix_text.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > Fix_text.tStartRefresh + 1 + (jitter/1000)-frameTolerance:
                    # keep track of stop time/frame for later
                    Fix_text.tStop = t  # not accounting for scr refresh
                    Fix_text.tStopRefresh = tThisFlipGlobal  # on global time
                    Fix_text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'Fix_text.stopped')
                    # update status
                    Fix_text.status = FINISHED
                    Fix_text.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=Fixation,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                Fixation.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if Fixation.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in Fixation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "Fixation" ---
        for thisComponent in Fixation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for Fixation
        Fixation.tStop = globalClock.getTime(format='float')
        Fixation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('Fixation.stopped', Fixation.tStop)
        # the Routine "Fixation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "trial" ---
        # create an object to store info about Routine trial
        trial = data.Routine(
            name='trial',
            components=[Word_txt, keyboard_resp, underline_poly, Ntrial_text],
        )
        trial.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        Word_txt.setText(stimulus)
        # create starting attributes for keyboard_resp
        keyboard_resp.keys = []
        keyboard_resp.rt = []
        _keyboard_resp_allKeys = []
        underline_poly.setFillColor([Col,Col,Col])
        underline_poly.setSize((0.075*length/2, 0.001))
        underline_poly.setLineColor([Col,Col,Col])
        Ntrial_text.setText(Ntrial
        )
        # Run 'Begin Routine' code from poly_trig_resp
        poly_resp_col = [0, 1, 0] 
        # store start times for trial
        trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        trial.tStart = globalClock.getTime(format='float')
        trial.status = STARTED
        thisExp.addData('trial.started', trial.tStart)
        trial.maxDuration = None
        # keep track of which components have finished
        trialComponents = trial.components
        for thisComponent in trial.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "trial" ---
        thisExp.currentRoutine = trial
        trial.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_loop, 'status') and thisTrials_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *Word_txt* updates
            
            # if Word_txt is starting this frame...
            if Word_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Word_txt.frameNStart = frameN  # exact frame index
                Word_txt.tStart = t  # local t and not account for scr refresh
                Word_txt.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Word_txt, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'Word_txt.started')
                # update status
                Word_txt.status = STARTED
                Word_txt.setAutoDraw(True)
            
            # if Word_txt is active this frame...
            if Word_txt.status == STARTED:
                # update params
                pass
            
            # if Word_txt is stopping this frame...
            if Word_txt.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > Word_txt.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    Word_txt.tStop = t  # not accounting for scr refresh
                    Word_txt.tStopRefresh = tThisFlipGlobal  # on global time
                    Word_txt.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'Word_txt.stopped')
                    # update status
                    Word_txt.status = FINISHED
                    Word_txt.setAutoDraw(False)
            
            # *keyboard_resp* updates
            waitOnFlip = False
            
            # if keyboard_resp is starting this frame...
            if keyboard_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                keyboard_resp.frameNStart = frameN  # exact frame index
                keyboard_resp.tStart = t  # local t and not account for scr refresh
                keyboard_resp.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(keyboard_resp, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'keyboard_resp.started')
                # update status
                keyboard_resp.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(keyboard_resp.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(keyboard_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if keyboard_resp is stopping this frame...
            if keyboard_resp.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > keyboard_resp.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    keyboard_resp.tStop = t  # not accounting for scr refresh
                    keyboard_resp.tStopRefresh = tThisFlipGlobal  # on global time
                    keyboard_resp.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'keyboard_resp.stopped')
                    # update status
                    keyboard_resp.status = FINISHED
                    keyboard_resp.status = FINISHED
            if keyboard_resp.status == STARTED and not waitOnFlip:
                theseKeys = keyboard_resp.getKeys(keyList=['n','m','q','w','e'], ignoreKeys=["escape"], waitRelease=False)
                _keyboard_resp_allKeys.extend(theseKeys)
                if len(_keyboard_resp_allKeys):
                    keyboard_resp.keys = _keyboard_resp_allKeys[0].name  # just the first key pressed
                    keyboard_resp.rt = _keyboard_resp_allKeys[0].rt
                    keyboard_resp.duration = _keyboard_resp_allKeys[0].duration
                    # was this correct?
                    if (keyboard_resp.keys == str('CorrectAns')) or (keyboard_resp.keys == 'CorrectAns'):
                        keyboard_resp.corr = 1
                    else:
                        keyboard_resp.corr = 0
                    # a response ends the routine
                    continueRoutine = False
            
            # *underline_poly* updates
            
            # if underline_poly is starting this frame...
            if underline_poly.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                underline_poly.frameNStart = frameN  # exact frame index
                underline_poly.tStart = t  # local t and not account for scr refresh
                underline_poly.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(underline_poly, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'underline_poly.started')
                # update status
                underline_poly.status = STARTED
                underline_poly.setAutoDraw(True)
            
            # if underline_poly is active this frame...
            if underline_poly.status == STARTED:
                # update params
                pass
            
            # if underline_poly is stopping this frame...
            if underline_poly.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > underline_poly.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    underline_poly.tStop = t  # not accounting for scr refresh
                    underline_poly.tStopRefresh = tThisFlipGlobal  # on global time
                    underline_poly.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'underline_poly.stopped')
                    # update status
                    underline_poly.status = FINISHED
                    underline_poly.setAutoDraw(False)
            
            # *Ntrial_text* updates
            
            # if Ntrial_text is starting this frame...
            if Ntrial_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                Ntrial_text.frameNStart = frameN  # exact frame index
                Ntrial_text.tStart = t  # local t and not account for scr refresh
                Ntrial_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(Ntrial_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'Ntrial_text.started')
                # update status
                Ntrial_text.status = STARTED
                Ntrial_text.setAutoDraw(True)
            
            # if Ntrial_text is active this frame...
            if Ntrial_text.status == STARTED:
                # update params
                pass
            
            # if Ntrial_text is stopping this frame...
            if Ntrial_text.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > Ntrial_text.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    Ntrial_text.tStop = t  # not accounting for scr refresh
                    Ntrial_text.tStopRefresh = tThisFlipGlobal  # on global time
                    Ntrial_text.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'Ntrial_text.stopped')
                    # update status
                    Ntrial_text.status = FINISHED
                    Ntrial_text.setAutoDraw(False)
            # Run 'Each Frame' code from poly_trig_resp
            # check if a response is given and set Trig 1 if it is correct
            # draw a green polygon if the response is correct
            # draw a red polygon if the respons is wrong
            # useful to check online the response
            
            if keyboard_resp.status == STARTED:
                if (len(theseKeys) > 0 and keyboard_resp.keys == str(CorrectAns)):
                    
                    RespTrig=99
                    poly_resp_col = [0, 1, 0] 
            
                elif (len(theseKeys) > 0 and keyboard_resp.keys != str(CorrectAns)): # or Trig 0.5 in all other cases
                    RespTrig=100
                    poly_resp_col = [1, 0, 0] 
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=trial,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                trial.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if trial.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in trial.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "trial" ---
        for thisComponent in trial.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for trial
        trial.tStop = globalClock.getTime(format='float')
        trial.tStopRefresh = tThisFlipGlobal
        thisExp.addData('trial.stopped', trial.tStop)
        # check responses
        if keyboard_resp.keys in ['', [], None]:  # No response was made
            keyboard_resp.keys = None
            # was no response the correct answer?!
            if str('CorrectAns').lower() == 'none':
               keyboard_resp.corr = 1;  # correct non-response
            else:
               keyboard_resp.corr = 0;  # failed to respond (incorrectly)
        # store data for trials_loop (TrialHandler)
        trials_loop.addData('keyboard_resp.keys',keyboard_resp.keys)
        trials_loop.addData('keyboard_resp.corr', keyboard_resp.corr)
        if keyboard_resp.keys != None:  # we had a response
            trials_loop.addData('keyboard_resp.rt', keyboard_resp.rt)
            trials_loop.addData('keyboard_resp.duration', keyboard_resp.duration)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if trial.maxDurationReached:
            routineTimer.addTime(-trial.maxDuration)
        elif trial.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # --- Prepare to start Routine "ISI_post" ---
        # create an object to store info about Routine ISI_post
        ISI_post = data.Routine(
            name='ISI_post',
            components=[ISI_post_txt, poly_resp],
        )
        ISI_post.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        poly_resp.setFillColor(poly_resp_col)
        poly_resp.setLineColor(poly_resp_col)
        # store start times for ISI_post
        ISI_post.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        ISI_post.tStart = globalClock.getTime(format='float')
        ISI_post.status = STARTED
        thisExp.addData('ISI_post.started', ISI_post.tStart)
        ISI_post.maxDuration = None
        # keep track of which components have finished
        ISI_postComponents = ISI_post.components
        for thisComponent in ISI_post.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "ISI_post" ---
        thisExp.currentRoutine = ISI_post
        ISI_post.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_loop, 'status') and thisTrials_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *ISI_post_txt* updates
            
            # if ISI_post_txt is starting this frame...
            if ISI_post_txt.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                ISI_post_txt.frameNStart = frameN  # exact frame index
                ISI_post_txt.tStart = t  # local t and not account for scr refresh
                ISI_post_txt.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(ISI_post_txt, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'ISI_post_txt.started')
                # update status
                ISI_post_txt.status = STARTED
                ISI_post_txt.setAutoDraw(True)
            
            # if ISI_post_txt is active this frame...
            if ISI_post_txt.status == STARTED:
                # update params
                pass
            
            # if ISI_post_txt is stopping this frame...
            if ISI_post_txt.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > ISI_post_txt.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    ISI_post_txt.tStop = t  # not accounting for scr refresh
                    ISI_post_txt.tStopRefresh = tThisFlipGlobal  # on global time
                    ISI_post_txt.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'ISI_post_txt.stopped')
                    # update status
                    ISI_post_txt.status = FINISHED
                    ISI_post_txt.setAutoDraw(False)
            
            # *poly_resp* updates
            
            # if poly_resp is starting this frame...
            if poly_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                poly_resp.frameNStart = frameN  # exact frame index
                poly_resp.tStart = t  # local t and not account for scr refresh
                poly_resp.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(poly_resp, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'poly_resp.started')
                # update status
                poly_resp.status = STARTED
                poly_resp.setAutoDraw(True)
            
            # if poly_resp is active this frame...
            if poly_resp.status == STARTED:
                # update params
                pass
            
            # if poly_resp is stopping this frame...
            if poly_resp.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > poly_resp.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    poly_resp.tStop = t  # not accounting for scr refresh
                    poly_resp.tStopRefresh = tThisFlipGlobal  # on global time
                    poly_resp.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'poly_resp.stopped')
                    # update status
                    poly_resp.status = FINISHED
                    poly_resp.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=ISI_post,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                ISI_post.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if ISI_post.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in ISI_post.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "ISI_post" ---
        for thisComponent in ISI_post.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for ISI_post
        ISI_post.tStop = globalClock.getTime(format='float')
        ISI_post.tStopRefresh = tThisFlipGlobal
        thisExp.addData('ISI_post.stopped', ISI_post.tStop)
        # Run 'End Routine' code from Ntrial_update
        Ntrial=Ntrial+1
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if ISI_post.maxDurationReached:
            routineTimer.addTime(-ISI_post.maxDuration)
        elif ISI_post.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisTrials_loop as finished
        if hasattr(thisTrials_loop, 'status'):
            thisTrials_loop.status = FINISHED
        # if awaiting a pause, pause now
        if trials_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_loop.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials_loop'
    trials_loop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "EndRun" ---
    # create an object to store info about Routine EndRun
    EndRun = data.Routine(
        name='EndRun',
        components=[EndRun_text1, EndRun_text2],
    )
    EndRun.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for EndRun
    EndRun.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    EndRun.tStart = globalClock.getTime(format='float')
    EndRun.status = STARTED
    thisExp.addData('EndRun.started', EndRun.tStart)
    EndRun.maxDuration = None
    # keep track of which components have finished
    EndRunComponents = EndRun.components
    for thisComponent in EndRun.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "EndRun" ---
    thisExp.currentRoutine = EndRun
    EndRun.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 4.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *EndRun_text1* updates
        
        # if EndRun_text1 is starting this frame...
        if EndRun_text1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            EndRun_text1.frameNStart = frameN  # exact frame index
            EndRun_text1.tStart = t  # local t and not account for scr refresh
            EndRun_text1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(EndRun_text1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'EndRun_text1.started')
            # update status
            EndRun_text1.status = STARTED
            EndRun_text1.setAutoDraw(True)
        
        # if EndRun_text1 is active this frame...
        if EndRun_text1.status == STARTED:
            # update params
            pass
        
        # if EndRun_text1 is stopping this frame...
        if EndRun_text1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > EndRun_text1.tStartRefresh + 4-frameTolerance:
                # keep track of stop time/frame for later
                EndRun_text1.tStop = t  # not accounting for scr refresh
                EndRun_text1.tStopRefresh = tThisFlipGlobal  # on global time
                EndRun_text1.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'EndRun_text1.stopped')
                # update status
                EndRun_text1.status = FINISHED
                EndRun_text1.setAutoDraw(False)
        
        # *EndRun_text2* updates
        
        # if EndRun_text2 is starting this frame...
        if EndRun_text2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            EndRun_text2.frameNStart = frameN  # exact frame index
            EndRun_text2.tStart = t  # local t and not account for scr refresh
            EndRun_text2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(EndRun_text2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'EndRun_text2.started')
            # update status
            EndRun_text2.status = STARTED
            EndRun_text2.setAutoDraw(True)
        
        # if EndRun_text2 is active this frame...
        if EndRun_text2.status == STARTED:
            # update params
            pass
        
        # if EndRun_text2 is stopping this frame...
        if EndRun_text2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > EndRun_text2.tStartRefresh + 4-frameTolerance:
                # keep track of stop time/frame for later
                EndRun_text2.tStop = t  # not accounting for scr refresh
                EndRun_text2.tStopRefresh = tThisFlipGlobal  # on global time
                EndRun_text2.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'EndRun_text2.stopped')
                # update status
                EndRun_text2.status = FINISHED
                EndRun_text2.setAutoDraw(False)
        # Run 'Each Frame' code from Endrun_code
        if session_nr==2:
            continueRoutine=False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=EndRun,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            EndRun.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if EndRun.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in EndRun.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "EndRun" ---
    for thisComponent in EndRun.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for EndRun
    EndRun.tStop = globalClock.getTime(format='float')
    EndRun.tStopRefresh = tThisFlipGlobal
    thisExp.addData('EndRun.stopped', EndRun.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if EndRun.maxDurationReached:
        routineTimer.addTime(-EndRun.maxDuration)
    elif EndRun.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-4.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "EndExp" ---
    # create an object to store info about Routine EndExp
    EndExp = data.Routine(
        name='EndExp',
        components=[EndExp_text1, EndExp_text2],
    )
    EndExp.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for EndExp
    EndExp.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    EndExp.tStart = globalClock.getTime(format='float')
    EndExp.status = STARTED
    thisExp.addData('EndExp.started', EndExp.tStart)
    EndExp.maxDuration = None
    # keep track of which components have finished
    EndExpComponents = EndExp.components
    for thisComponent in EndExp.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "EndExp" ---
    thisExp.currentRoutine = EndExp
    EndExp.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 3.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *EndExp_text1* updates
        
        # if EndExp_text1 is starting this frame...
        if EndExp_text1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            EndExp_text1.frameNStart = frameN  # exact frame index
            EndExp_text1.tStart = t  # local t and not account for scr refresh
            EndExp_text1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(EndExp_text1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'EndExp_text1.started')
            # update status
            EndExp_text1.status = STARTED
            EndExp_text1.setAutoDraw(True)
        
        # if EndExp_text1 is active this frame...
        if EndExp_text1.status == STARTED:
            # update params
            pass
        
        # if EndExp_text1 is stopping this frame...
        if EndExp_text1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > EndExp_text1.tStartRefresh + 3-frameTolerance:
                # keep track of stop time/frame for later
                EndExp_text1.tStop = t  # not accounting for scr refresh
                EndExp_text1.tStopRefresh = tThisFlipGlobal  # on global time
                EndExp_text1.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'EndExp_text1.stopped')
                # update status
                EndExp_text1.status = FINISHED
                EndExp_text1.setAutoDraw(False)
        
        # *EndExp_text2* updates
        
        # if EndExp_text2 is starting this frame...
        if EndExp_text2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            EndExp_text2.frameNStart = frameN  # exact frame index
            EndExp_text2.tStart = t  # local t and not account for scr refresh
            EndExp_text2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(EndExp_text2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'EndExp_text2.started')
            # update status
            EndExp_text2.status = STARTED
            EndExp_text2.setAutoDraw(True)
        
        # if EndExp_text2 is active this frame...
        if EndExp_text2.status == STARTED:
            # update params
            pass
        
        # if EndExp_text2 is stopping this frame...
        if EndExp_text2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > EndExp_text2.tStartRefresh + 3-frameTolerance:
                # keep track of stop time/frame for later
                EndExp_text2.tStop = t  # not accounting for scr refresh
                EndExp_text2.tStopRefresh = tThisFlipGlobal  # on global time
                EndExp_text2.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'EndExp_text2.stopped')
                # update status
                EndExp_text2.status = FINISHED
                EndExp_text2.setAutoDraw(False)
        # Run 'Each Frame' code from EndExp_code
        if session_nr != 2:
            continueRoutine=False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=EndExp,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            EndExp.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if EndExp.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in EndExp.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "EndExp" ---
    for thisComponent in EndExp.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for EndExp
    EndExp.tStop = globalClock.getTime(format='float')
    EndExp.tStopRefresh = tThisFlipGlobal
    thisExp.addData('EndExp.stopped', EndExp.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if EndExp.maxDurationReached:
        routineTimer.addTime(-EndExp.maxDuration)
    elif EndExp.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-3.000000)
    thisExp.nextEntry()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
