document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const resultCard = document.getElementById('result-card');
    const predVal = document.getElementById('pred-val');
    const btnText = document.querySelector('.btn-text');
    const btnLoader = document.getElementById('btn-loader');
    const graphsSection = document.getElementById('graphs-section');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Show loading state
        btnText.style.display = 'none';
        btnLoader.style.display = 'block';

        const data = {
            TV: document.getElementById('tv').value,
            Radio: document.getElementById('radio').value,
            Newspaper: document.getElementById('newspaper').value
        };

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.ok) {
                // Animate prediction value
                animateValue(predVal, 0, result.prediction, 1000);
                
                // Show results
                resultCard.style.display = 'flex';
                resultCard.style.animation = 'fadeInUp 0.5s ease forwards';
                
                // Render graphs
                if (result.graphs && result.graphs.length > 0) {
                    graphsSection.style.display = 'grid';
                    graphsSection.style.animation = 'fadeInUp 0.7s ease forwards';
                    
                    const graph1Data = JSON.parse(result.graphs[0]);
                    const graph2Data = JSON.parse(result.graphs[1]);
                    
                    Plotly.newPlot('graph1', graph1Data.data, graph1Data.layout, {responsive: true});
                    Plotly.newPlot('graph2', graph2Data.data, graph2Data.layout, {responsive: true});
                }
            } else {
                alert('Error: ' + result.error);
            }
        } catch (error) {
            alert('An error occurred. Please try again.');
            console.error(error);
        } finally {
            // Hide loading state
            btnText.style.display = 'block';
            btnLoader.style.display = 'none';
        }
    });

    // Animate number function
    function animateValue(obj, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            obj.innerHTML = (progress * (end - start) + start).toFixed(2);
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    }
});

// Add CSS keyframes dynamically
const style = document.createElement('style');
style.innerHTML = `
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
`;
document.head.appendChild(style);
