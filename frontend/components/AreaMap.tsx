"use client";
import React, { useEffect, useState } from 'react';
import Map, { Marker, Popup, NavigationControl } from 'react-map-gl';
import 'mapbox-gl/dist/mapbox-gl.css';
import { MapPin } from 'lucide-react';

const MAPBOX_TOKEN = process.env.NEXT_PUBLIC_MAPBOX_TOKEN;

interface Area {
    id: number;
    name: string;
    lat?: number;
    lng?: number;
    score?: number;
}

export default function AreaMap({ areas }: { areas: Area[] }) {
    const [viewState, setViewState] = useState({
        latitude: 25.2048,
        longitude: 55.2708,
        zoom: 10
    });

    return (
        <div className="h-[600px] w-full rounded-xl overflow-hidden shadow-lg border border-gray-100">
            <Map
                {...viewState}
                onMove={evt => setViewState(evt.viewState)}
                style={{ width: '100%', height: '100%' }}
                mapStyle="mapbox://styles/mapbox/dark-v11"
                mapboxAccessToken={MAPBOX_TOKEN}
            >
                <NavigationControl position="top-right" />

                {areas.map(area => (
                    area.lat && area.lng && (
                        <Marker key={area.id} latitude={area.lat} longitude={area.lng}>
                            <div className="group relative">
                                <MapPin className="text-emerald-500 w-8 h-8 hover:scale-110 transition-transform cursor-pointer drop-shadow-lg" fill="currentColor" />
                                <div className="absolute -top-10 left-1/2 -translate-x-1/2 bg-white px-2 py-1 rounded shadow-md text-xs font-bold whitespace-nowrap opacity-0 group-hover:opacity-100 transition-opacity">
                                    {area.name} ({area.score})
                                </div>
                            </div>
                        </Marker>
                    )
                ))}
            </Map>
        </div>
    );
}
