import { useState, useEffect } from 'react';
import SpecialistCard from '../components/SpecialistCard';

export default function SpecialistsPage() {
    const [doctors, setDoctors] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch('/api/doctors')
            .then(response => response.json())
            .then(data => {
                setDoctors(data);
                setLoading(false);
            })
            .catch(error => {
                console.error('Error fetching doctors:', error);
                setLoading(false);
            });
    }, []);

    if (loading) return <div style={{ textAlign: 'center', marginTop: '50px', color: 'white' }}>Загрузка...</div>;

    return (
        <div className="specialist-container">
            <section className="specialists" id="Specialists">
                <div className="specialists-grid">
                    {doctors.map(doctor => (
                        <SpecialistCard key={doctor.id} doctor={doctor} />
                    ))}
                </div >
            </section>
        </div >
    );
}
