import { doctors } from '../data/mockData';
import SpecialistCard from '../components/SpecialistCard';

export default function SpecialistsPage() {
    return (
        <div className="specialist-container">
            <section className="specialists" id="Specialists">
                <div className="specialists-grid">
                    {doctors.map(doctor => (
                        <SpecialistCard key={doctor.id} doctor={doctor} />
                    ))}
                </div>
            </section>
        </div>
    );
}