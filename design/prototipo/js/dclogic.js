// Base mínima dos componentes das telas (estado + render).
class DCLogic{constructor(p){this.props=p||{};this.state={}}setState(s){Object.assign(this.state,typeof s==='function'?s(this.state):s);render()}}
