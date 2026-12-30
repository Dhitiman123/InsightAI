import { forwardRef } from "react";

const Input = forwardRef(function Input(
  { label, type = "text", ...props },
  ref,
) {
  return (
    <div className="flex flex-col gap-2">
      <label className="font-medium">{label}</label>

      <input
        ref={ref}
        type={type}
        className="
                    border
                    rounded-lg
                    px-4
                    py-2
                    outline-none
                    focus:ring-2
                    focus:ring-blue-500
                "
        {...props}
      />
    </div>
  );
});

export default Input;
