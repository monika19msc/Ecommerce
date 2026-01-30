// LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FCHG
    // Implements AuthService.CHG() per LLD specification
// CHG: CHG-NEWPROJECT-2026-001
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FLLD
    // REQ: FR-001, FR-002, FR-003, FR-004, FR-005
    // TEST: ITC-ANALYTICS-001, ITC-AUTH-001, ITC-AUTH-002, ITC-AUTH-003, ITC-AUTH-004
    // Implements AuthService.LLD() per LLD specification
// LLD: LLD-AUTHENTICATION-&-AUT-001
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FNOTES
    // Implements AuthService.NOTES() per LLD specification
// NOTES: Module: Authentication & Authorization Implements Service per LLD specification
// Dynamic configuration for New Project
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ffunction
    // Implements AuthService.function() per LLD specification
(function(window) {
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FAPP_CONFIG
        // Implements AuthService.APP_CONFIG() per LLD specification
    window.APP_CONFIG = {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FAPI_BASE_URL
            // Implements AuthService.API_BASE_URL() per LLD specification
        API_BASE_URL: 'http://localhost:5008/api', // Default for local development
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FFRONTEND_PORT
            // Implements AuthService.FRONTEND_PORT() per LLD specification
        FRONTEND_PORT: 3015,
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FBACKEND_PORT
            // Implements AuthService.BACKEND_PORT() per LLD specification
        BACKEND_PORT: 5008,
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FIP_ADDRESS
            // Implements AuthService.IP_ADDRESS() per LLD specification
        IP_ADDRESS: '178.18.243.243',
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FPROJECT_NAME
            // Implements AuthService.PROJECT_NAME() per LLD specification
        PROJECT_NAME: 'New Project',
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FCORS_ENABLED
            // Implements AuthService.CORS_ENABLED() per LLD specification
        CORS_ENABLED: true
    };

    // Override for Docker environment if needed
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
        // Implements AuthService.if() per LLD specification
    if (window.location.hostname === 'localhost' && window.location.port === '3015') {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FAPI_BASE_URL
            // Implements AuthService.API_BASE_URL() per LLD specification
        window.APP_CONFIG.API_BASE_URL = 'http://localhost:5008/api';
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
        // Implements AuthService.if() per LLD specification
    } else if (window.location.hostname === '178.18.243.243' && window.location.port === '3015') {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FAPI_BASE_URL
            // Implements AuthService.API_BASE_URL() per LLD specification
        window.APP_CONFIG.API_BASE_URL = 'http://178.18.243.243:5008/api';
    }
})(this);