/******************* 
 * Meg_Prosp1 *
 *******************/


// store info about the experiment session:
let expName = 'MEG_PROSP1';  // from the Builder filename that created this script
let expInfo = {
    'Participant ID Number': '',
    'Session Number': '',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
var Ntrial, trialRowRange, subject_nr, session_nr, WordFinger, NonWordFinger, WordKey, NonWordKey, Sessions, Curr_Session;
var Col;
var CorrectAns;
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color([0, 0, 0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(Initial_codeRoutineBegin());
flowScheduler.add(Initial_codeRoutineEachFrame());
flowScheduler.add(Initial_codeRoutineEnd());
flowScheduler.add(BaseInstr1RoutineBegin());
flowScheduler.add(BaseInstr1RoutineEachFrame());
flowScheduler.add(BaseInstr1RoutineEnd());
flowScheduler.add(BaseInstr2RoutineBegin());
flowScheduler.add(BaseInstr2RoutineEachFrame());
flowScheduler.add(BaseInstr2RoutineEnd());
flowScheduler.add(Instructions2RoutineBegin());
flowScheduler.add(Instructions2RoutineEachFrame());
flowScheduler.add(Instructions2RoutineEnd());
flowScheduler.add(Instr3RoutineBegin());
flowScheduler.add(Instr3RoutineEachFrame());
flowScheduler.add(Instr3RoutineEnd());
const trials_loopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trials_loopLoopBegin(trials_loopLoopScheduler));
flowScheduler.add(trials_loopLoopScheduler);
flowScheduler.add(trials_loopLoopEnd);




flowScheduler.add(EndRunRoutineBegin());
flowScheduler.add(EndRunRoutineEachFrame());
flowScheduler.add(EndRunRoutineEnd());
flowScheduler.add(EndExpRoutineBegin());
flowScheduler.add(EndExpRoutineEachFrame());
flowScheduler.add(EndExpRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'PSYC378_Baseline.xlsx', 'path': 'PSYC378_Baseline.xlsx'},
    {'name': 'PSYC378_intention-posttest.xlsx', 'path': 'PSYC378_intention-posttest.xlsx'},
    {'name': 'PSYC378_intention-pretest.xlsx', 'path': 'PSYC378_intention-pretest.xlsx'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.EXP);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2026.2.5';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + ((((((("data/" + expInfo["Participant ID Number"]) + "_") + expInfo["Session Number"]) + "_") + expName) + "_") + expInfo["date"]));
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var Initial_codeClock;
var Ntrial;
var trialRowRange;
var subject_nr;
var session_nr;
var WordFinger;
var NonWordFinger;
var WordKey;
var NonWordKey;
var Sessions;
var Curr_Session;
var BaseInstr1Clock;
var Baseinstr1_t1;
var Baseinstr1_key;
var BaseInstr2Clock;
var Instructions2Clock;
var text_2;
var text_3;
var Instr2_key;
var Instr3Clock;
var text;
var Instr3_key1;
var FixationClock;
var Fix_text;
var Col;
var Ntrial_code;
var trialClock;
var Word_txt;
var keyboard_resp;
var underline_poly;
var nTrialOpacity;
var Ntrial_text;
var poly_resp_col;
var ISI_postClock;
var ISI_post_txt;
var poly_resp;
var EndRunClock;
var EndRun_text1;
var EndRun_text2;
var EndExpClock;
var EndExp_text1;
var EndExp_text2;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "Initial_code"
  Initial_codeClock = new util.Clock();
  // Run 'Begin Experiment' code from Counterb_code
  // Initialize Trials (they will be reinitialized before the real experiment)
  Ntrial = 1;
  
  // Change number of trials based off of rows in spreadsheet read, depending on if piloting or not.
  console.log(PILOTING);
  if (PILOTING) {
      trialRowRange = "0:10";
  } else {
      trialRowRange = "0:50";
  }
  
  subject_nr = parseInt(expInfo['Participant ID Number']);
  session_nr = parseInt(expInfo['Session Number']);
  
  // Disabled Respone Finger Counterbalancing
  WordFinger = 'pointer / index finger';
  NonWordFinger = 'middle finger';
  WordKey = 'n';
  NonWordKey = 'm';
  
  // generate session lists and get current session
  Sessions = ['Baseline', 'intention-pretest', 'intention-posttest'];
  Curr_Session = Sessions[session_nr - 1];
  
  if (!PILOTING && Curr_Session === 'Baseline') {
      trialRowRange = "0:20";
  }
  // Initialize components for Routine "BaseInstr1"
  BaseInstr1Clock = new util.Clock();
  Baseinstr1_t1 = new visual.TextStim({
    win: psychoJS.window,
    name: 'Baseinstr1_t1',
    text: "Welcome to this experiment!\n\nPlease press 'Space' to continue.",
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: 0.0 
  });
  
  Baseinstr1_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "BaseInstr2"
  BaseInstr2Clock = new util.Clock();
  // Initialize components for Routine "Instructions2"
  Instructions2Clock = new util.Clock();
  text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_2',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: 0.0 
  });
  
  text_3 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_3',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.5)], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -1.0 
  });
  
  Instr2_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "Instr3"
  Instr3Clock = new util.Clock();
  text = new visual.TextStim({
    win: psychoJS.window,
    name: 'text',
    text: 'If the word is "Blue", press "Q"\n\nIf the word is "Purple", press "W"\n\nIf the word is "Green", press "E"\n\nPress "Space" to start!',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  Instr3_key1 = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "Fixation"
  FixationClock = new util.Clock();
  Fix_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'Fix_text',
    text: '+',
    font: 'Courier New',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('black'),  opacity: 1,
    depth: 0.0 
  });
  
  // Run 'Begin Experiment' code from underline_code
  Col = 0;
  // Run 'Begin Experiment' code from Ntrial_code
  Ntrial_code = 1;
  
  // Initialize components for Routine "trial"
  trialClock = new util.Clock();
  Word_txt = new visual.TextStim({
    win: psychoJS.window,
    name: 'Word_txt',
    text: '',
    font: 'Courier New',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('black'),  opacity: 1,
    depth: 0.0 
  });
  
  keyboard_resp = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  underline_poly = new visual.Rect ({
    win: psychoJS.window, name: 'underline_poly', 
    width: [1.0, 1.0][0], height: [1.0, 1.0][1],
    ori: 0, 
    pos: [0, (- 0.05)], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color('white'), 
    colorSpace: 'rgb', 
    opacity: 1, 
    depth: -2, 
    interpolate: true, 
  });
  
  // Run 'Begin Experiment' code from toggle_Ntrial_text
  if (PILOTING) {
      nTrialOpacity = 1;
  } else {
      nTrialOpacity = 0;
  }
  
  Ntrial_text = new visual.TextStim({
    win: psychoJS.window,
    name: 'Ntrial_text',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.95, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: nTrialOpacity,
    depth: -4.0 
  });
  
  // Run 'Begin Experiment' code from poly_trig_resp
  poly_resp_col = [0, 1, 0];
  
  // Initialize components for Routine "ISI_post"
  ISI_postClock = new util.Clock();
  ISI_post_txt = new visual.TextStim({
    win: psychoJS.window,
    name: 'ISI_post_txt',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: 0.0 
  });
  
  poly_resp = new visual.Rect ({
    win: psychoJS.window, name: 'poly_resp', 
    width: [0.05, 0.1][0], height: [0.05, 0.1][1],
    ori: 0, 
    pos: [0, 0], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color('white'), 
    colorSpace: 'rgb', 
    opacity: 1, 
    depth: -1, 
    interpolate: true, 
  });
  
  // Initialize components for Routine "EndRun"
  EndRunClock = new util.Clock();
  EndRun_text1 = new visual.TextStim({
    win: psychoJS.window,
    name: 'EndRun_text1',
    text: 'This session has ended',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: 0.0 
  });
  
  EndRun_text2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'EndRun_text2',
    text: 'Wait for instructions from the experimenters.',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.5)], draggable: false, height: 0.08,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -1.0 
  });
  
  // Initialize components for Routine "EndExp"
  EndExpClock = new util.Clock();
  EndExp_text1 = new visual.TextStim({
    win: psychoJS.window,
    name: 'EndExp_text1',
    text: 'The experiment is over.\n',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: 0.0 
  });
  
  EndExp_text2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'EndExp_text2',
    text: 'Thank you for participating!',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.5)], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: 1,
    depth: -1.0 
  });
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var Initial_codeMaxDurationReached;
var Initial_codeMaxDuration;
var Initial_codeComponents;
function Initial_codeRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Initial_code' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Initial_codeClock.reset();
    routineTimer.reset();
    Initial_codeMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('Initial_code.started', globalClock.getTime());
    Initial_codeMaxDuration = null
    // keep track of which components have finished
    Initial_codeComponents = [];
    
    Initial_codeComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Initial_codeRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Initial_code' ---
    // get current time
    t = Initial_codeClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Initial_codeComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Initial_codeRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Initial_code' ---
    Initial_codeComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Initial_code.stopped', globalClock.getTime());
    // the Routine "Initial_code" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var BaseInstr1MaxDurationReached;
var _Baseinstr1_key_allKeys;
var BaseInstr1MaxDuration;
var BaseInstr1Components;
function BaseInstr1RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'BaseInstr1' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    BaseInstr1Clock.reset();
    routineTimer.reset();
    BaseInstr1MaxDurationReached = false;
    // update component parameters for each repeat
    Baseinstr1_key.keys = undefined;
    Baseinstr1_key.rt = undefined;
    _Baseinstr1_key_allKeys = [];
    psychoJS.experiment.addData('BaseInstr1.started', globalClock.getTime());
    BaseInstr1MaxDuration = null
    // keep track of which components have finished
    BaseInstr1Components = [];
    BaseInstr1Components.push(Baseinstr1_t1);
    BaseInstr1Components.push(Baseinstr1_key);
    
    BaseInstr1Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function BaseInstr1RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'BaseInstr1' ---
    // get current time
    t = BaseInstr1Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Baseinstr1_t1* updates
    if (t >= 0.0 && Baseinstr1_t1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Baseinstr1_t1.tStart = t;  // (not accounting for frame time here)
      Baseinstr1_t1.frameNStart = frameN;  // exact frame index
      
      Baseinstr1_t1.setAutoDraw(true);
    }
    
    
    // if Baseinstr1_t1 is active this frame...
    if (Baseinstr1_t1.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *Baseinstr1_key* updates
    if (t >= 0.0 && Baseinstr1_key.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Baseinstr1_key.tStart = t;  // (not accounting for frame time here)
      Baseinstr1_key.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { Baseinstr1_key.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { Baseinstr1_key.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { Baseinstr1_key.clearEvents(); });
    }
    
    // if Baseinstr1_key is active this frame...
    if (Baseinstr1_key.status === PsychoJS.Status.STARTED) {
      let theseKeys = Baseinstr1_key.getKeys({
        keyList: typeof ['y','n','left','right','space'] === 'string' ? [['y','n','left','right','space']] : ['y','n','left','right','space'], 
        waitRelease: false
      });
      _Baseinstr1_key_allKeys = _Baseinstr1_key_allKeys.concat(theseKeys);
      if (_Baseinstr1_key_allKeys.length > 0) {
        Baseinstr1_key.keys = _Baseinstr1_key_allKeys[_Baseinstr1_key_allKeys.length - 1].name;  // just the last key pressed
        Baseinstr1_key.rt = _Baseinstr1_key_allKeys[_Baseinstr1_key_allKeys.length - 1].rt;
        Baseinstr1_key.duration = _Baseinstr1_key_allKeys[_Baseinstr1_key_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // Run 'Each Frame' code from BaseInstr1_run
    if ((Curr_Session !== "Baseline")) {
        continueRoutine = false;
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    BaseInstr1Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function BaseInstr1RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'BaseInstr1' ---
    BaseInstr1Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('BaseInstr1.stopped', globalClock.getTime());
    Baseinstr1_key.stop();
    // the Routine "BaseInstr1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var BaseInstr2MaxDurationReached;
var BaseInstr2MaxDuration;
var BaseInstr2Components;
function BaseInstr2RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'BaseInstr2' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    BaseInstr2Clock.reset();
    routineTimer.reset();
    BaseInstr2MaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('BaseInstr2.started', globalClock.getTime());
    BaseInstr2MaxDuration = null
    // keep track of which components have finished
    BaseInstr2Components = [];
    
    BaseInstr2Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function BaseInstr2RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'BaseInstr2' ---
    // get current time
    t = BaseInstr2Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from BaseInstr2_run
    if ((Curr_Session !== "Baseline")) {
        continueRoutine = false;
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    BaseInstr2Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function BaseInstr2RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'BaseInstr2' ---
    BaseInstr2Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('BaseInstr2.stopped', globalClock.getTime());
    // the Routine "BaseInstr2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instructions2MaxDurationReached;
var _Instr2_key_allKeys;
var Instructions2MaxDuration;
var Instructions2Components;
function Instructions2RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instructions2' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instructions2Clock.reset();
    routineTimer.reset();
    Instructions2MaxDurationReached = false;
    // update component parameters for each repeat
    text_2.setText("For words, press " + WordKey + " with your " + WordFinger + ".\n\nFor non-words, press " +NonWordKey + " with your " + NonWordFinger + ".");
    text_3.setText("Current Session: " + Curr_Session);
    Instr2_key.keys = undefined;
    Instr2_key.rt = undefined;
    _Instr2_key_allKeys = [];
    psychoJS.experiment.addData('Instructions2.started', globalClock.getTime());
    Instructions2MaxDuration = null
    // keep track of which components have finished
    Instructions2Components = [];
    Instructions2Components.push(text_2);
    Instructions2Components.push(text_3);
    Instructions2Components.push(Instr2_key);
    
    Instructions2Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instructions2RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instructions2' ---
    // get current time
    t = Instructions2Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_2* updates
    if (t >= 0.0 && text_2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_2.tStart = t;  // (not accounting for frame time here)
      text_2.frameNStart = frameN;  // exact frame index
      
      text_2.setAutoDraw(true);
    }
    
    
    // if text_2 is active this frame...
    if (text_2.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_3* updates
    if (t >= 0.0 && text_3.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_3.tStart = t;  // (not accounting for frame time here)
      text_3.frameNStart = frameN;  // exact frame index
      
      text_3.setAutoDraw(true);
    }
    
    
    // if text_3 is active this frame...
    if (text_3.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *Instr2_key* updates
    if (t >= 0.0 && Instr2_key.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr2_key.tStart = t;  // (not accounting for frame time here)
      Instr2_key.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { Instr2_key.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { Instr2_key.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { Instr2_key.clearEvents(); });
    }
    
    // if Instr2_key is active this frame...
    if (Instr2_key.status === PsychoJS.Status.STARTED) {
      let theseKeys = Instr2_key.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _Instr2_key_allKeys = _Instr2_key_allKeys.concat(theseKeys);
      if (_Instr2_key_allKeys.length > 0) {
        Instr2_key.keys = _Instr2_key_allKeys[_Instr2_key_allKeys.length - 1].name;  // just the last key pressed
        Instr2_key.rt = _Instr2_key_allKeys[_Instr2_key_allKeys.length - 1].rt;
        Instr2_key.duration = _Instr2_key_allKeys[_Instr2_key_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instructions2Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instructions2RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instructions2' ---
    Instructions2Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instructions2.stopped', globalClock.getTime());
    Instr2_key.stop();
    // the Routine "Instructions2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var Instr3MaxDurationReached;
var _Instr3_key1_allKeys;
var maxDurationReached;
var Instr3MaxDuration;
var Instr3Components;
function Instr3RoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Instr3' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    Instr3Clock.reset();
    routineTimer.reset();
    Instr3MaxDurationReached = false;
    // update component parameters for each repeat
    Instr3_key1.keys = undefined;
    Instr3_key1.rt = undefined;
    _Instr3_key1_allKeys = [];
    psychoJS.experiment.addData('Instr3.started', globalClock.getTime());
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((Curr_Session == 'Baseline'));
    maxDurationReached = false
    Instr3MaxDuration = null
    // keep track of which components have finished
    Instr3Components = [];
    Instr3Components.push(text);
    Instr3Components.push(Instr3_key1);
    
    Instr3Components.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function Instr3RoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Instr3' ---
    // get current time
    t = Instr3Clock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text* updates
    if (t >= 0 && text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text.tStart = t;  // (not accounting for frame time here)
      text.frameNStart = frameN;  // exact frame index
      
      text.setAutoDraw(true);
    }
    
    
    // if text is active this frame...
    if (text.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *Instr3_key1* updates
    if (t >= 0.0 && Instr3_key1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Instr3_key1.tStart = t;  // (not accounting for frame time here)
      Instr3_key1.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { Instr3_key1.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { Instr3_key1.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { Instr3_key1.clearEvents(); });
    }
    
    // if Instr3_key1 is active this frame...
    if (Instr3_key1.status === PsychoJS.Status.STARTED) {
      let theseKeys = Instr3_key1.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _Instr3_key1_allKeys = _Instr3_key1_allKeys.concat(theseKeys);
      if (_Instr3_key1_allKeys.length > 0) {
        Instr3_key1.keys = _Instr3_key1_allKeys[_Instr3_key1_allKeys.length - 1].name;  // just the last key pressed
        Instr3_key1.rt = _Instr3_key1_allKeys[_Instr3_key1_allKeys.length - 1].rt;
        Instr3_key1.duration = _Instr3_key1_allKeys[_Instr3_key1_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    Instr3Components.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function Instr3RoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Instr3' ---
    Instr3Components.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Instr3.stopped', globalClock.getTime());
    Instr3_key1.stop();
    // the Routine "Instr3" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var trials_loop;
function trials_loopLoopBegin(trials_loopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials_loop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: TrialHandler.importConditions(psychoJS.serverManager, (("PSYC378_" + Curr_Session) + ".xlsx"), trialRowRange),
      seed: 42, name: 'trials_loop'
    });
    psychoJS.experiment.addLoop(trials_loop); // add the loop to the experiment
    currentLoop = trials_loop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    trials_loop.forEach(function() {
      snapshot = trials_loop.getSnapshot();
    
      trials_loopLoopScheduler.add(importConditions(snapshot));
      trials_loopLoopScheduler.add(FixationRoutineBegin(snapshot));
      trials_loopLoopScheduler.add(FixationRoutineEachFrame());
      trials_loopLoopScheduler.add(FixationRoutineEnd(snapshot));
      trials_loopLoopScheduler.add(trialRoutineBegin(snapshot));
      trials_loopLoopScheduler.add(trialRoutineEachFrame());
      trials_loopLoopScheduler.add(trialRoutineEnd(snapshot));
      trials_loopLoopScheduler.add(ISI_postRoutineBegin(snapshot));
      trials_loopLoopScheduler.add(ISI_postRoutineEachFrame());
      trials_loopLoopScheduler.add(ISI_postRoutineEnd(snapshot));
      trials_loopLoopScheduler.add(trials_loopLoopEndIteration(trials_loopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function trials_loopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials_loop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trials_loopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var FixationMaxDurationReached;
var CorrectAns;
var FixationMaxDuration;
var FixationComponents;
function FixationRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'Fixation' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    FixationClock.reset();
    routineTimer.reset();
    FixationMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from underline_code
    if ((underline === "yes")) {
        Col = (- 1);
    } else {
        Col = 0;
    }
    
    // Run 'Begin Routine' code from CorrectAns_code
    if (((stimulus_type === "ong") && (corr_resp === "word"))) {
        CorrectAns = WordKey;
    } else {
        if (((stimulus_type === "ong") && (corr_resp === "nonword"))) {
            CorrectAns = NonWordKey;
        } else {
            if ((stimulus_type === "pmcue")) {
                CorrectAns = corr_resp;
            }
        }
    }
    
    psychoJS.experiment.addData('Fixation.started', globalClock.getTime());
    FixationMaxDuration = null
    // keep track of which components have finished
    FixationComponents = [];
    FixationComponents.push(Fix_text);
    
    FixationComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function FixationRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'Fixation' ---
    // get current time
    t = FixationClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Fix_text* updates
    if (t >= 0.0 && Fix_text.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Fix_text.tStart = t;  // (not accounting for frame time here)
      Fix_text.frameNStart = frameN;  // exact frame index
      
      Fix_text.setAutoDraw(true);
    }
    
    
    // if Fix_text is active this frame...
    if (Fix_text.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + (1 + (jitter / 1000)) - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (Fix_text.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      Fix_text.tStop = t;  // not accounting for scr refresh
      Fix_text.frameNStop = frameN;  // exact frame index
      // update status
      Fix_text.status = PsychoJS.Status.FINISHED;
      Fix_text.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    FixationComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function FixationRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'Fixation' ---
    FixationComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    psychoJS.experiment.addData('Fixation.stopped', globalClock.getTime());
    // the Routine "Fixation" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var trialMaxDurationReached;
var _keyboard_resp_allKeys;
var trialMaxDuration;
var trialComponents;
function trialRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'trial' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    trialClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    trialMaxDurationReached = false;
    // update component parameters for each repeat
    Word_txt.setText(stimulus);
    keyboard_resp.keys = undefined;
    keyboard_resp.rt = undefined;
    _keyboard_resp_allKeys = [];
    underline_poly.setFillColor(new util.Color([Col, Col, Col]));
    underline_poly.setSize([((0.075 * length) / 2), 0.001]);
    underline_poly.setLineColor(new util.Color([Col, Col, Col]));
    Ntrial_text.setText(Ntrial
    );
    // Run 'Begin Routine' code from poly_trig_resp
    poly_resp_col = [0, 1, 0];
    
    psychoJS.experiment.addData('trial.started', globalClock.getTime());
    trialMaxDuration = null
    // keep track of which components have finished
    trialComponents = [];
    trialComponents.push(Word_txt);
    trialComponents.push(keyboard_resp);
    trialComponents.push(underline_poly);
    trialComponents.push(Ntrial_text);
    
    trialComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var RespTrig;
function trialRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'trial' ---
    // get current time
    t = trialClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *Word_txt* updates
    if (t >= 0.0 && Word_txt.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      Word_txt.tStart = t;  // (not accounting for frame time here)
      Word_txt.frameNStart = frameN;  // exact frame index
      
      Word_txt.setAutoDraw(true);
    }
    
    
    // if Word_txt is active this frame...
    if (Word_txt.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (Word_txt.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      Word_txt.tStop = t;  // not accounting for scr refresh
      Word_txt.frameNStop = frameN;  // exact frame index
      // update status
      Word_txt.status = PsychoJS.Status.FINISHED;
      Word_txt.setAutoDraw(false);
    }
    
    
    // *keyboard_resp* updates
    if (t >= 0.0 && keyboard_resp.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      keyboard_resp.tStart = t;  // (not accounting for frame time here)
      keyboard_resp.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { keyboard_resp.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { keyboard_resp.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { keyboard_resp.clearEvents(); });
    }
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (keyboard_resp.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      keyboard_resp.tStop = t;  // not accounting for scr refresh
      keyboard_resp.frameNStop = frameN;  // exact frame index
      // update status
      keyboard_resp.status = PsychoJS.Status.FINISHED;
      frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (keyboard_resp.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        keyboard_resp.tStop = t;  // not accounting for scr refresh
        keyboard_resp.frameNStop = frameN;  // exact frame index
        // update status
        keyboard_resp.status = PsychoJS.Status.FINISHED;
        keyboard_resp.status = PsychoJS.Status.FINISHED;
          }
        
      }
      
      // if keyboard_resp is active this frame...
      if (keyboard_resp.status === PsychoJS.Status.STARTED) {
        let theseKeys = keyboard_resp.getKeys({
          keyList: typeof ['n','m','q','w','e'] === 'string' ? [['n','m','q','w','e']] : ['n','m','q','w','e'], 
          waitRelease: false
        });
        _keyboard_resp_allKeys = _keyboard_resp_allKeys.concat(theseKeys);
        if (_keyboard_resp_allKeys.length > 0) {
          keyboard_resp.keys = _keyboard_resp_allKeys[0].name;  // just the first key pressed
          keyboard_resp.rt = _keyboard_resp_allKeys[0].rt;
          keyboard_resp.duration = _keyboard_resp_allKeys[0].duration;
          // was this correct?
          if (keyboard_resp.keys == 'CorrectAns') {
              keyboard_resp.corr = 1;
          } else {
              keyboard_resp.corr = 0;
          }
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      
      // *underline_poly* updates
      if (t >= 0.0 && underline_poly.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        underline_poly.tStart = t;  // (not accounting for frame time here)
        underline_poly.frameNStart = frameN;  // exact frame index
        
        underline_poly.setAutoDraw(true);
      }
      
      
      // if underline_poly is active this frame...
      if (underline_poly.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (underline_poly.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        underline_poly.tStop = t;  // not accounting for scr refresh
        underline_poly.frameNStop = frameN;  // exact frame index
        // update status
        underline_poly.status = PsychoJS.Status.FINISHED;
        underline_poly.setAutoDraw(false);
      }
      
      
      // *Ntrial_text* updates
      if (t >= 0.0 && Ntrial_text.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        Ntrial_text.tStart = t;  // (not accounting for frame time here)
        Ntrial_text.frameNStart = frameN;  // exact frame index
        
        Ntrial_text.setAutoDraw(true);
      }
      
      
      // if Ntrial_text is active this frame...
      if (Ntrial_text.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (Ntrial_text.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        Ntrial_text.tStop = t;  // not accounting for scr refresh
        Ntrial_text.frameNStop = frameN;  // exact frame index
        // update status
        Ntrial_text.status = PsychoJS.Status.FINISHED;
        Ntrial_text.setAutoDraw(false);
      }
      
      // Run 'Each Frame' code from poly_trig_resp
      if ((keyboard_resp.status === PsychoJS.Status.STARTED)) {
          if (((theseKeys.length > 0) && (keyboard_resp.keys === CorrectAns.toString()))) {
              RespTrig = 99;
              poly_resp_col = [0, 1, 0];
          } else {
              if (((theseKeys.length > 0) && (keyboard_resp.keys !== CorrectAns.toString()))) {
                  RespTrig = 100;
                  poly_resp_col = [1, 0, 0];
              }
          }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      trialComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function trialRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'trial' ---
      trialComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('trial.stopped', globalClock.getTime());
      // was no response the correct answer?!
      if (keyboard_resp.keys === undefined) {
        if (['None','none',undefined].includes('CorrectAns')) {
           keyboard_resp.corr = 1;  // correct non-response
        } else {
           keyboard_resp.corr = 0;  // failed to respond (incorrectly)
        }
      }
      // store data for current loop
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(keyboard_resp.corr, level);
      }
      psychoJS.experiment.addData('keyboard_resp.keys', keyboard_resp.keys);
      psychoJS.experiment.addData('keyboard_resp.corr', keyboard_resp.corr);
      if (typeof keyboard_resp.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('keyboard_resp.rt', keyboard_resp.rt);
          psychoJS.experiment.addData('keyboard_resp.duration', keyboard_resp.duration);
          routineTimer.reset();
          }
      
      keyboard_resp.stop();
      if (routineForceEnded) {
          routineTimer.reset();} else if (trialMaxDurationReached) {
          trialClock.add(trialMaxDuration);
      } else {
          trialClock.add(3.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var ISI_postMaxDurationReached;
var ISI_postMaxDuration;
var ISI_postComponents;
function ISI_postRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'ISI_post' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      ISI_postClock.reset(routineTimer.getTime());
      routineTimer.add(1.000000);
      ISI_postMaxDurationReached = false;
      // update component parameters for each repeat
      poly_resp.setFillColor(new util.Color(poly_resp_col));
      poly_resp.setLineColor(new util.Color(poly_resp_col));
      psychoJS.experiment.addData('ISI_post.started', globalClock.getTime());
      ISI_postMaxDuration = null
      // keep track of which components have finished
      ISI_postComponents = [];
      ISI_postComponents.push(ISI_post_txt);
      ISI_postComponents.push(poly_resp);
      
      ISI_postComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function ISI_postRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'ISI_post' ---
      // get current time
      t = ISI_postClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *ISI_post_txt* updates
      if (t >= 0.0 && ISI_post_txt.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        ISI_post_txt.tStart = t;  // (not accounting for frame time here)
        ISI_post_txt.frameNStart = frameN;  // exact frame index
        
        ISI_post_txt.setAutoDraw(true);
      }
      
      
      // if ISI_post_txt is active this frame...
      if (ISI_post_txt.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (ISI_post_txt.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        ISI_post_txt.tStop = t;  // not accounting for scr refresh
        ISI_post_txt.frameNStop = frameN;  // exact frame index
        // update status
        ISI_post_txt.status = PsychoJS.Status.FINISHED;
        ISI_post_txt.setAutoDraw(false);
      }
      
      
      // *poly_resp* updates
      if (t >= 0.0 && poly_resp.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        poly_resp.tStart = t;  // (not accounting for frame time here)
        poly_resp.frameNStart = frameN;  // exact frame index
        
        poly_resp.setAutoDraw(true);
      }
      
      
      // if poly_resp is active this frame...
      if (poly_resp.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (poly_resp.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        poly_resp.tStop = t;  // not accounting for scr refresh
        poly_resp.frameNStop = frameN;  // exact frame index
        // update status
        poly_resp.status = PsychoJS.Status.FINISHED;
        poly_resp.setAutoDraw(false);
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      ISI_postComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function ISI_postRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'ISI_post' ---
      ISI_postComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('ISI_post.stopped', globalClock.getTime());
      // Run 'End Routine' code from Ntrial_update
      Ntrial = (Ntrial + 1);
      
      if (routineForceEnded) {
          routineTimer.reset();} else if (ISI_postMaxDurationReached) {
          ISI_postClock.add(ISI_postMaxDuration);
      } else {
          ISI_postClock.add(1.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var EndRunMaxDurationReached;
var EndRunMaxDuration;
var EndRunComponents;
function EndRunRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'EndRun' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      EndRunClock.reset(routineTimer.getTime());
      routineTimer.add(4.000000);
      EndRunMaxDurationReached = false;
      // update component parameters for each repeat
      psychoJS.experiment.addData('EndRun.started', globalClock.getTime());
      EndRunMaxDuration = null
      // keep track of which components have finished
      EndRunComponents = [];
      EndRunComponents.push(EndRun_text1);
      EndRunComponents.push(EndRun_text2);
      
      EndRunComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function EndRunRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'EndRun' ---
      // get current time
      t = EndRunClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *EndRun_text1* updates
      if (t >= 0.0 && EndRun_text1.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        EndRun_text1.tStart = t;  // (not accounting for frame time here)
        EndRun_text1.frameNStart = frameN;  // exact frame index
        
        EndRun_text1.setAutoDraw(true);
      }
      
      
      // if EndRun_text1 is active this frame...
      if (EndRun_text1.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 4 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (EndRun_text1.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        EndRun_text1.tStop = t;  // not accounting for scr refresh
        EndRun_text1.frameNStop = frameN;  // exact frame index
        // update status
        EndRun_text1.status = PsychoJS.Status.FINISHED;
        EndRun_text1.setAutoDraw(false);
      }
      
      
      // *EndRun_text2* updates
      if (t >= 0.0 && EndRun_text2.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        EndRun_text2.tStart = t;  // (not accounting for frame time here)
        EndRun_text2.frameNStart = frameN;  // exact frame index
        
        EndRun_text2.setAutoDraw(true);
      }
      
      
      // if EndRun_text2 is active this frame...
      if (EndRun_text2.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 4 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (EndRun_text2.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        EndRun_text2.tStop = t;  // not accounting for scr refresh
        EndRun_text2.frameNStop = frameN;  // exact frame index
        // update status
        EndRun_text2.status = PsychoJS.Status.FINISHED;
        EndRun_text2.setAutoDraw(false);
      }
      
      // Run 'Each Frame' code from Endrun_code
      if ((session_nr === 3)) {
          continueRoutine = false;
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      EndRunComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function EndRunRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'EndRun' ---
      EndRunComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('EndRun.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (EndRunMaxDurationReached) {
          EndRunClock.add(EndRunMaxDuration);
      } else {
          EndRunClock.add(4.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var EndExpMaxDurationReached;
var EndExpMaxDuration;
var EndExpComponents;
function EndExpRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'EndExp' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      EndExpClock.reset(routineTimer.getTime());
      routineTimer.add(3.000000);
      EndExpMaxDurationReached = false;
      // update component parameters for each repeat
      psychoJS.experiment.addData('EndExp.started', globalClock.getTime());
      EndExpMaxDuration = null
      // keep track of which components have finished
      EndExpComponents = [];
      EndExpComponents.push(EndExp_text1);
      EndExpComponents.push(EndExp_text2);
      
      EndExpComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function EndExpRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'EndExp' ---
      // get current time
      t = EndExpClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *EndExp_text1* updates
      if (t >= 0.0 && EndExp_text1.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        EndExp_text1.tStart = t;  // (not accounting for frame time here)
        EndExp_text1.frameNStart = frameN;  // exact frame index
        
        EndExp_text1.setAutoDraw(true);
      }
      
      
      // if EndExp_text1 is active this frame...
      if (EndExp_text1.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (EndExp_text1.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        EndExp_text1.tStop = t;  // not accounting for scr refresh
        EndExp_text1.frameNStop = frameN;  // exact frame index
        // update status
        EndExp_text1.status = PsychoJS.Status.FINISHED;
        EndExp_text1.setAutoDraw(false);
      }
      
      
      // *EndExp_text2* updates
      if (t >= 0.0 && EndExp_text2.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        EndExp_text2.tStart = t;  // (not accounting for frame time here)
        EndExp_text2.frameNStart = frameN;  // exact frame index
        
        EndExp_text2.setAutoDraw(true);
      }
      
      
      // if EndExp_text2 is active this frame...
      if (EndExp_text2.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (EndExp_text2.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        EndExp_text2.tStop = t;  // not accounting for scr refresh
        EndExp_text2.frameNStop = frameN;  // exact frame index
        // update status
        EndExp_text2.status = PsychoJS.Status.FINISHED;
        EndExp_text2.setAutoDraw(false);
      }
      
      // Run 'Each Frame' code from EndExp_code
      if ((session_nr !== 3)) {
          continueRoutine = false;
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      EndExpComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function EndExpRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'EndExp' ---
      EndExpComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('EndExp.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (EndExpMaxDurationReached) {
          EndExpClock.add(EndExpMaxDuration);
      } else {
          EndExpClock.add(3.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
function importConditions(currentLoop) {
    return async function () {
      psychoJS.importAttributes(currentLoop.getCurrentTrial());
      return Scheduler.Event.NEXT;
      };
  }
  
  
async function quitPsychoJS(message, isCompleted) {
    // Check for and save orphaned data
    if (psychoJS.experiment.isEntryEmpty()) {
      psychoJS.experiment.nextEntry();
    }
    psychoJS.window.close();
    psychoJS.quit({message: message, isCompleted: isCompleted});
    
    return Scheduler.Event.QUIT;
  }
