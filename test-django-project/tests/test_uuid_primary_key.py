import uuid

import pytest
from testapp.models import SampleModel


@pytest.mark.django_db
def test_pk_is_generated_on_instantiation():
    assert isinstance(SampleModel().pk, uuid.UUID)


@pytest.mark.django_db
def test_bulk_create_generates_distinct_pks():
    objs = SampleModel.objects.bulk_create([SampleModel(), SampleModel()])
    assert len({obj.pk for obj in objs}) == 2
    assert SampleModel.objects.count() == 2
