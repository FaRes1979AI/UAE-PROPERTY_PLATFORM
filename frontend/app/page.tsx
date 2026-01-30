"use client";
import { useEffect, useState } from 'react';
import axios from 'axios';
import AreaMap from '../components/AreaMap';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { Trophy, TrendingUp, Building } from 'lucide-react';

export default function Home() {
    const [topAreas, setTopAreas] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        async function fetchData() {
            try {
                const res = await axios.get(`${process.env.NEXT_PUBLIC_API_URL}/areas/top`);
                setTopAreas(res.data);
            } catch (e) {
                console.error(e);
            } finally {
                setLoading(false);
            }
        }
        fetchData();
    }, []);

    if (loading) return <div className="min-h-screen flex items-center justify-center bg-gray-900 text-white">Loading Intelligence Platform...</div>;

    const mapData = topAreas.map((item: any) => ({
        id: item.area.id,
        name: item.area.name,
        // Mock coordinates if missing, ideally from DB
        lat: 25.2 + (Math.random() * 0.1),
        lng: 55.27 + (Math.random() * 0.1),
        score: item.score
    }));

    return (
        <main className="min-h-screen bg-slate-950 text-slate-100 p-8">
            <header className="mb-10 text-center">
                <h1 className="text-4xl font-bold bg-gradient-to-r from-emerald-400 to-cyan-400 bg-clip-text text-transparent mb-2">
                    UAE Property Intelligence
                </h1>
                <p className="text-slate-400">AI-Powered Investment Scoring & Analytics</p>
            </header>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 max-w-7xl mx-auto">

                {/* Left Column: Top Areas List */}
                <div className="lg:col-span-1 space-y-4">
                    <h2 className="text-xl font-semibold flex items-center gap-2">
                        <Trophy className="text-yellow-400" /> Top Investment Areas
                    </h2>
                    <div className="space-y-3">
                        {topAreas.map((item: any, idx) => (
                            <div key={item.area.id} className="bg-slate-900 border border-slate-800 p-4 rounded-xl hover:border-emerald-500/50 transition-colors cursor-pointer group">
                                <div className="flex justify-between items-start mb-2">
                                    <span className="bg-slate-800 px-2 py-0.5 rounded text-xs text-slate-400">#{idx + 1}</span>
                                    <span className="text-emerald-400 font-bold text-xl">{item.score.toFixed(0)}</span>
                                </div>
                                <h3 className="font-bold text-lg mb-1 group-hover:text-emerald-300">{item.area.name}</h3>
                                <div className="text-sm text-slate-400 flex justify-between">
                                    <span>AED {item.stats.avg_price_aed?.toLocaleString()}</span>
                                    <span className="flex items-center gap-1"><Building size={12} /> {item.stats.listing_count}</span>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>

                {/* Right Column: Map & Charts */}
                <div className="lg:col-span-2 space-y-8">
                    <section>
                        <div className="flex justify-between items-center mb-4">
                            <h2 className="text-xl font-semibold">Geospatial Heatmap</h2>
                            <span className="text-xs text-slate-500 bg-slate-900 px-2 py-1 rounded">Live Data</span>
                        </div>
                        <AreaMap areas={mapData} />
                    </section>

                    <section className="bg-slate-900 p-6 rounded-xl border border-slate-800">
                        <h2 className="text-xl font-semibold mb-6 flex items-center gap-2">
                            <TrendingUp className="text-cyan-400" /> Market Demand Analysis
                        </h2>
                        <div className="h-64">
                            <ResponsiveContainer width="100%" height="100%">
                                <BarChart data={topAreas}>
                                    <XAxis dataKey="area.name" stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} />
                                    <YAxis stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} />
                                    <Tooltip
                                        contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '8px' }}
                                        itemStyle={{ color: '#e2e8f0' }}
                                    />
                                    <Bar dataKey="stats.demand_index" fill="#22d3ee" radius={[4, 4, 0, 0]} />
                                </BarChart>
                            </ResponsiveContainer>
                        </div>
                    </section>
                </div>

            </div>
        </main>
    );
}
