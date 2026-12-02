import { lazy, Suspense, useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import Footer from './components/Footer';
import HomePage from './pages/HomePage';

// Остальные страницы и модалка грузятся отдельными чанками: на главной
// не нужен код страницы услуги и формы записи (работа № 12 — оптимизация).
const ServicesPage = lazy(() => import('./pages/ServicesPage'));
const ServiceInfoPage = lazy(() => import('./pages/ServiceInfoPage'));
const SpecialistsPage = lazy(() => import('./pages/SpecialistsPage'));
const AppointmentModal = lazy(() => import('./components/AppointmentModal'));

import './styles/main.css';
import './styles/services.css';
import './styles/specialist.css';
import './styles/modal.css';

function PageFallback() {
    return (
        <div style={{ minHeight: '60vh', textAlign: 'center', marginTop: '50px', color: '#333' }}>
            Загрузка…
        </div>
    );
}

function App() {
    const [isModalOpen, setIsModalOpen] = useState(false);
    const [selectedService, setSelectedService] = useState(null);

    const openModal = (service = null) => {
        setSelectedService(service);
        setIsModalOpen(true);
    };

    return (
        <Router>
            <div style={{ display: 'flex', flexDirection: 'column', minHeight: '100vh', width: '100%' }}>
                <Header />
                <main style={{ flex: 1 }}>
                    <Suspense fallback={<PageFallback />}>
                        <Routes>
                            <Route path="/" element={<HomePage />} />
                            <Route path="/services" element={<ServicesPage onBook={openModal} />} />
                            <Route path="/services/:id" element={<ServiceInfoPage onBook={openModal} />} />
                            <Route path="/specialists" element={<SpecialistsPage />} />
                        </Routes>
                    </Suspense>
                </main>
                <Footer />

                {isModalOpen && (
                    <Suspense fallback={null}>
                        <AppointmentModal
                            isOpen={isModalOpen}
                            onClose={() => setIsModalOpen(false)}
                            initialService={selectedService}
                        />
                    </Suspense>
                )}
            </div>
        </Router>
    );
}

export default App;
