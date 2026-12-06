from types import SimpleNamespace

import pytest

from encryption.encryption import AesEncryption
from kvStore.kv_store_with_login import KVStoreWithLogin


class StubAuthentication:
    passwords = {"alice": "test-password", "bob": "test-password"}

    def login(self, credentials):
        return self.passwords.get(credentials.userID) == credentials.password


@pytest.fixture
def store():
    return KVStoreWithLogin(StubAuthentication(), AesEncryption())


def test_put_stores_ciphertext_and_get_returns_plaintext(store):
    alice = SimpleNamespace(userID="alice", password="test-password")
    value = "hello 🌍"

    assert store.put(alice, "message", value) is True

    stored_value = store.store["alice"]["message"]
    assert isinstance(stored_value, bytes)
    assert stored_value != value.encode("utf-8")
    assert store.get(alice, "message") == value


def test_put_overwrites_existing_value(store):
    alice = SimpleNamespace(userID="alice", password="test-password")

    store.put(alice, "message", "first")
    store.put(alice, "message", "second")

    assert store.get(alice, "message") == "second"


def test_users_have_separate_keys_even_with_same_password(store):
    alice = SimpleNamespace(userID="alice", password="test-password")
    bob = SimpleNamespace(userID="bob", password="test-password")

    store.put(alice, "message", "alice's value")
    store.put(bob, "other", "bob's other value")
    assert store.get(bob, "message") is None

    store.put(bob, "message", "bob's value")

    assert store.get(alice, "message") == "alice's value"
    assert store.get(bob, "message") == "bob's value"


@pytest.mark.parametrize(
    ("user_id", "password"),
    [("alice", "wrong-password"), ("unknown", "test-password")],
)
def test_invalid_credentials_cannot_read_or_overwrite(store, user_id, password):
    alice = SimpleNamespace(userID="alice", password="test-password")
    invalid = SimpleNamespace(userID=user_id, password=password)
    store.put(alice, "message", "original")

    with pytest.raises(Exception, match="^Unauthorized request$"):
        store.get(invalid, "message")

    with pytest.raises(Exception, match="^Unauthorized request$"):
        store.put(invalid, "message", "overwrite")

    assert store.get(alice, "message") == "original"


def test_missing_key_after_first_write_returns_none(store):
    alice = SimpleNamespace(userID="alice", password="test-password")
    store.put(alice, "existing", "value")

    assert store.get(alice, "missing") is None


def test_missing_key_before_first_write_returns_none(store):
    alice = SimpleNamespace(userID="alice", password="test-password")

    assert store.get(alice, "missing") is None