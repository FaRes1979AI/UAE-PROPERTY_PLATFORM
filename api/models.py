from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Date, JSON, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from .db import Base

class Area(Base):
    __tablename__ = "areas"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    emirate = Column(String)
    # user "Mapbox (or compatible map SDK)" - using PostGIS
    # geom = Column(Geometry("MULTIPOLYGON")) # Simplified for API to avoid heavy geo deps if not needed, but required for geospatial
    centroid = Column(Geometry("POINT"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    properties = relationship("Property", back_populates="area")
    scores = relationship("OpportunityScore", back_populates="area")
    stats = relationship("MarketStats", back_populates="area")

class Property(Base):
    __tablename__ = "properties"
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String)
    external_id = Column(String)
    url = Column(String)
    area_id = Column(Integer, ForeignKey("areas.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    area = relationship("Area", back_populates="properties")
    snapshots = relationship("PropertySnapshot", back_populates="property")

class PropertySnapshot(Base):
    __tablename__ = "property_snapshots"
    id = Column(Integer, primary_key=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    fetched_at = Column(DateTime(timezone=True), server_default=func.now())
    price_aed = Column(Numeric(15, 2))
    bedrooms = Column(Integer)
    bathrooms = Column(Integer)
    size_sqft = Column(Numeric(10, 2))
    
    property = relationship("Property", back_populates="snapshots")

class MarketStats(Base):
    __tablename__ = "market_stats"
    id = Column(Integer, primary_key=True)
    area_id = Column(Integer, ForeignKey("areas.id"))
    avg_price_aed = Column(Numeric(15, 2))
    listing_count = Column(Integer)
    demand_index = Column(Numeric(10, 2))
    
    area = relationship("Area", back_populates="stats")

class OpportunityScore(Base):
    __tablename__ = "opportunity_scores"
    id = Column(Integer, primary_key=True)
    area_id = Column(Integer, ForeignKey("areas.id"))
    score = Column(Numeric(5, 2))
    components_json = Column(JSON)
    scored_at = Column(DateTime(timezone=True), server_default=func.now())
    
    area = relationship("Area", back_populates="scores")
