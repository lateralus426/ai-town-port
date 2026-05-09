## ADDED Requirements

### Requirement: Renderer test suite
The system SHALL provide a comprehensive pytest test suite for the Raylib renderer located in `ai-town-py/renderer/`. The test suite MUST cover all public modules, including assets loading, input handling, sprite animation, conversation HUD, game board rendering, and the main window loop.

#### Scenario: Verify assets loading
- **WHEN** the assets module loads the map JSON and sprite sheets
- **THEN** the function returns valid data structures and loads textures without raising an exception.

#### Scenario: Validate input handling
- **WHEN** WASD keys are pressed via the input handler
- **THEN** the player's position vector updates correctly according to the input direction.

#### Scenario: Check player sprite animation progression
- **WHEN** the player sprite `update(dt)` method is called over time
- **THEN** the `frame_index` cycles through the defined animation frames at the expected rate.

#### Scenario: Ensure conversation HUD renders without error
- **WHEN** the conversation HUD draw method is invoked with a player position
- **THEN** no Raylib drawing functions raise exceptions and the placeholder text appears.

#### Scenario: Confirm game board renders tile layers in correct order
- **WHEN** the game board render method is called with a configured camera
- **THEN** ground tiles are drawn first, followed by decoration tiles, then object layers.

#### Scenario: Main window loop executes without crashes
- **WHEN** the `main_window.run_application()` function is executed in a test harness with Raylib functions mocked
- **THEN** the loop iterates at least one cycle and exits cleanly when a termination condition is simulated.
