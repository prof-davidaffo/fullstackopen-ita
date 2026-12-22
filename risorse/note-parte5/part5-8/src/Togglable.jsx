import React, { useState, useImperativeHandle } from 'react'

export default function Togglable({ buttonLabel, children, ref }) {
  const [visible, setVisible] = useState(false)
  const toggleVisibility = () => setVisible(value => !value)
  useImperativeHandle(ref, () => ({ toggleVisibility }))
  return <div>
    {!visible && <button onClick={toggleVisibility}>{buttonLabel}</button>}
    <div style={{ display: visible ? '' : 'none' }}>{children}<button onClick={toggleVisibility}>cancel</button></div>
  </div>
}
