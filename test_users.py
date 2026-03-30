import pytest
import requests
from pydantic import BaseModel, Field, field_validator


class Geo(BaseModel):
    lat: str = Field(..., description="Latitude", min_length=1, max_length=20)
    lng: str = Field(..., description="Longitude", min_length=1, max_length=20)

    @field_validator('lat', 'lng')
    @classmethod
    def check_coords(cls, v):
        float(v)
        return v


class Address(BaseModel):
    street: str = Field(..., description="Street", min_length=1, max_length=100)
    suite: str = Field(..., description="Suite", min_length=1, max_length=50)
    city: str = Field(..., description="City", min_length=1, max_length=100)
    zipcode: str = Field(..., description="Zipcode", min_length=1, max_length=20)
    geo: Geo = Field(..., description="Geo")


class Company(BaseModel):
    name: str = Field(..., description="Company name", min_length=1, max_length=100)
    catchPhrase: str = Field(..., description="Catch phrase", min_length=1, max_length=200)
    bs: str = Field(..., description="Bs", min_length=1, max_length=100)


class User(BaseModel):
    id: int = Field(..., description="User id", ge=1, le=10)
    name: str = Field(..., description="Name", min_length=1, max_length=100)
    username: str = Field(..., description="Username", min_length=1, max_length=50)
    email: str = Field(..., description="Email", min_length=1, max_length=100)
    address: Address = Field(..., description="Address")
    phone: str = Field(..., description="Phone", min_length=1, max_length=50)
    website: str = Field(..., description="Website", min_length=1, max_length=100)
    company: Company = Field(..., description="Company")


@pytest.mark.parametrize("user_id", list(range(1, 11)))
def test_user_validation(base_url, user_id):
    response = requests.get(f"{base_url}/users/{user_id}")
    assert response.status_code == 200
    user = User.model_validate(response.json())
    assert user.id == user_id