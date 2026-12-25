# hsm-dispatcher-py project changelog

## Version 0.2.3

Changed:
- a diagram with a `do/` activity or with several regions in a state, which
  libcyberiadamlpp 1.3 reads, is refused with a clear error.

## Version 0.2.2

Added:
- `hsmd.conventions`: the convention comments and the ASCII names of the
  elements, shared by the code generators (moved from `hsm-to-python`).

## Version 0.2.1

Added:
- `hsmd.session.Channel`, `LogWriter` and the step helpers `history_row()`,
  `active()`, `fired()`: the protocol pieces for the other sessions, e.g. the
  observed session of an HSM-ROS2 controller.

## Version 0.2.0

Added:
- the step by step execution: `Dispatcher.step()` handles one event of the
  queue, `tick(run=False)` only queues the due events, `machines()` and
  `queued()` list the started machines and the pending events;
- `Dispatcher(..., timers=False)`: no time events, the `timed` component
  types (`Timer`, `Clock`) muted, the timeouts come from a recorded log;
- `hsmd.stream`: the stream of timed events, read and written (seconds,
  `+delta`, ISO 8601, the `timers` header);
- `hsmd.session`: the session of the CyberiadaPro editor on stdin and stdout
  (JSON-RPC 2.0): a virtual clock, the event, input and time steps, runs at a
  speed, the replay of a stream, the saved log, the state and the history of
  the machine; `python -m hsmd.session DOCUMENT`.

Changed:
- the modules are the package `hsmd` (`hsmd.reader`, `hsmd.components`,
  ...), one directory in `dist-packages` or `site-packages` instead of the
  `hsmd_*` modules; `import hsmd` is unchanged.

## Version 0.1.0

Added:
- the dispatcher of the CyberiadaML state machine diagrams: the reader over
  the `CyberiadaML` binding, the run-to-completion event queue ordered by
  the priority of the components, the hierarchy with the `actionFirst` and
  `exitFirst` orders, the `propagate` and `block` flags, the special events
  `ANY` and `UNKNOWN`, choice and completion transitions;
- the components: the base class, the registry, the local and shared
  visibility, the standard `Timer` (periodic or `once()`), `Log`, `Clock`
  (the local time and the `ALARM`) and `Console` (`LINE`, `EOF` from the
  input), exported by `hsmd`;
- the outcomes, the trace, the snapshot and the restore;
- the selection of the machines to run, the namespace of the application
  for the action text, the formal and informal comments kept for the
  application;
- the machine written in Python: the declarations (`Machine`, `State`, the
  pseudostates, `On`, `Transition`, `Declaration`), functions for the code,
  no `CyberiadaML` at run time (`hsmd_model`, `hsmd_build`);
- the declared API of the component types (`signals`, `variables`,
  `describe()`) and the time events of `tick()` with a period
  (`TIME_TICK`, `TIME_TICK_1S`, `TIME_TICK_1M`, `TIME_TICK_1H`);
- the scenario tests (30 scenarios, also run through the declarations with
  `--built`), the architecture document and the interface specification
  (`docs/API.md`, `docs/API-ru.md`);
- the pip installation and the Debian package; the `CyberiadaML` module from
  the binding or from the pure-Python interface of cyberiadaml-py 1.8
  (Python 3.8+; not installed by pip on Windows before 3.10, where the
  binding serves), the package accepts either.
