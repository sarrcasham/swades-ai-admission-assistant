// Agent Visualization and Management
class AgentManager {
    constructor() {
        this.agents = {
            'language': { name: 'Language Detection', icon: '🌐', element: null },
            'intent': { name: 'Intent Detection', icon: '🎯', element: null },
            'info': { name: 'Information Retrieval', icon: '📊', element: null },
            'app': { name: 'Application Handler', icon: '📝', element: null }
        };
        this.currentStep = 0;
    }

    initializeAgentElements() {
        this.agents.language.element = document.getElementById('agentLanguage');
        this.agents.intent.element = document.getElementById('agentIntent');
        this.agents.info.element = document.getElementById('agentInfo');
        this.agents.app.element = document.getElementById('agentApp');
    }

    activateAgent(agentKey) {
        const agent = this.agents[agentKey];
        if (agent && agent.element) {
            const dot = agent.element.querySelector('.status-dot');
            dot.classList.add('processing');
            dot.classList.remove('active');
        }
    }

    deactivateAgent(agentKey) {
        const agent = this.agents[agentKey];
        if (agent && agent.element) {
            const dot = agent.element.querySelector('.status-dot');
            dot.classList.remove('processing');
            dot.classList.add('active');
        }
    }

    resetAllAgents() {
        Object.keys(this.agents).forEach(key => {
            const agent = this.agents[key];
            if (agent.element) {
                const dot = agent.element.querySelector('.status-dot');
                dot.classList.remove('processing', 'active');
            }
        });
    }
}

// Workflow Visualization
class WorkflowVisualizer {
    constructor() {
        this.panel = document.getElementById('workflowPanel');
        this.steps = {
            1: { element: document.getElementById('step1'), title: 'Language Detection', agents: ['language'] },
            2: { element: document.getElementById('step2'), title: 'Intent Recognition', agents: ['intent'] },
            3: { element: document.getElementById('step3'), title: 'Data Retrieval', agents: ['info'] },
            4: { element: document.getElementById('step4'), title: 'Response', agents: ['app'] }
        };
    }

    show() {
        this.panel.style.display = 'block';
    }

    hide() {
        this.panel.style.display = 'none';
    }

    updateStep(stepNumber, status) {
        const step = this.steps[stepNumber];
        if (step && step.element) {
            const statusDiv = step.element.querySelector('.step-status');
            statusDiv.textContent = status;

            if (status.includes('Processing') || status.includes('✓')) {
                step.element.classList.add(status.includes('Processing') ? 'processing' : 'completed');
            }
        }
    }

    reset() {
        Object.keys(this.steps).forEach(key => {
            const step = this.steps[key];
            if (step.element) {
                step.element.classList.remove('processing', 'completed');
                step.element.querySelector('.step-status').textContent = 'Waiting...';
            }
        });
    }
}

// Create global instances
const agentManager = new AgentManager();
const workflowVisualizer = new WorkflowVisualizer();

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('Initializing agents...');
    agentManager.initializeAgentElements();
});
