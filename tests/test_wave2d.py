import numpy as np

from wave2d import Wave2DConfig, advance_wave, initialize_wave_field, simulate_wave


def test_initialize_wave_field_shape():
    field = initialize_wave_field(32, 32)
    assert field.shape == (32, 32)


def test_initialize_wave_field_centered():
    field = initialize_wave_field(32, 32, center_x=0.5, center_y=0.5)
    assert np.isfinite(field).all()
    assert field.max() > 0.9


def test_advance_wave_returns_same_shape():
    u = initialize_wave_field(16, 16)
    u_prev = u.copy()
    u_next = advance_wave(u, u_prev, c=1.0, dt=0.01, dx=1.0, dy=1.0)
    assert u_next.shape == u.shape


def test_simulate_wave_generates_history():
    config = Wave2DConfig(nx=16, ny=16, nt=10, dt=0.01, dx=1.0, dy=1.0)
    history, final_state, times = simulate_wave(config)

    assert history.shape == (10, 16, 16)
    assert final_state.shape == (16, 16)
    assert len(times) == 10
    assert np.isfinite(history).all()
