import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for n in range(num_terms):
        term = first_term + (n * common_difference)
        sequence.append(term)
    return sequence

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Arithmetic Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title
    st.title("🔢 Arithmetic Sequence Generator")
    st.markdown("Generate arithmetic sequences with custom parameters")
    
    # Create input section
    st.header("Input Parameters")
    
    # Create three columns for inputs
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=0.1,
            help="The first term of the arithmetic sequence"
        )
    
    with col2:
        common_difference = st.number_input(
            "Common Difference (d)",
            value=1.0,
            step=0.1,
            help="The constant difference between consecutive terms"
        )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (maximum 1000)"
        )
    
    # Validation and error handling
    if num_terms <= 0:
        st.error("❌ Number of terms must be a positive integer")
        return
    
    if num_terms > 1000:
        st.warning("⚠️ Number of terms limited to 1000 for performance reasons")
        num_terms = 1000
    
    # Generate sequence button (optional - could be real-time)
    st.header("Generated Sequence")
    
    try:
        # Generate the arithmetic sequence
        sequence = generate_arithmetic_sequence(first_term, common_difference, int(num_terms))
        
        # Display sequence information
        st.success(f"✅ Generated {len(sequence)} terms successfully")
        
        # Display formula
        st.latex(f"a_n = {first_term} + (n-1) \\times {common_difference}")
        
        # Display the sequence in a more readable format
        if len(sequence) <= 50:
            # For smaller sequences, display all terms in a formatted way
            sequence_str = ", ".join([f"{term:g}" for term in sequence])
            st.text_area(
                "Arithmetic Sequence:",
                value=sequence_str,
                height=100,
                help="All terms of the arithmetic sequence"
            )
        else:
            # For larger sequences, show first and last few terms
            first_10 = sequence[:10]
            last_10 = sequence[-10:]
            
            first_str = ", ".join([f"{term:g}" for term in first_10])
            last_str = ", ".join([f"{term:g}" for term in last_10])
            
            display_text = f"{first_str} ... {last_str}"
            
            st.text_area(
                f"Arithmetic Sequence (showing first and last 10 terms):",
                value=display_text,
                height=100,
                help="First and last 10 terms of the arithmetic sequence"
            )
        
        # Display sequence statistics
        st.subheader("Sequence Statistics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("First Term", f"{sequence[0]:g}")
        
        with col2:
            st.metric("Last Term", f"{sequence[-1]:g}")
        
        with col3:
            st.metric("Sum of Terms", f"{sum(sequence):g}")
        
        with col4:
            st.metric("Average", f"{sum(sequence)/len(sequence):g}")
        
        # Additional information
        with st.expander("📊 View All Terms (Table Format)"):
            # Create a table view for better readability
            import pandas as pd
            
            # Create dataframe with term number and value
            df_data = {
                "Term Number (n)": list(range(1, len(sequence) + 1)),
                "Term Value (aₙ)": sequence
            }
            df = pd.DataFrame(df_data)
            
            # Display the dataframe
            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )
        
        # Download option
        with st.expander("💾 Download Sequence"):
            # Create downloadable content
            sequence_text = "\n".join([f"Term {i+1}: {term:g}" for i, term in enumerate(sequence)])
            
            st.download_button(
                label="Download as Text File",
                data=sequence_text,
                file_name=f"arithmetic_sequence_{first_term}_{common_difference}_{num_terms}.txt",
                mime="text/plain"
            )
    
    except Exception as e:
        st.error(f"❌ An error occurred while generating the sequence: {str(e)}")
        st.info("Please check your input values and try again.")
    
    # Information section
    with st.sidebar:
        st.header("ℹ️ About Arithmetic Sequences")
        st.markdown("""
        An **arithmetic sequence** is a sequence of numbers where the difference between consecutive terms is constant.
        
        **Formula:**
        ```
        aₙ = a₁ + (n-1)d
        ```
        
        Where:
        - `aₙ` = nth term
        - `a₁` = first term
        - `d` = common difference
        - `n` = term number
        
        **Examples:**
        - 2, 4, 6, 8, 10... (a₁=2, d=2)
        - 5, 8, 11, 14, 17... (a₁=5, d=3)
        - 10, 7, 4, 1, -2... (a₁=10, d=-3)
        """)
        
        st.header("🎯 Tips")
        st.markdown("""
        - Use **positive** common difference for increasing sequences
        - Use **negative** common difference for decreasing sequences
        - **Zero** common difference creates a constant sequence
        - Decimal values are supported for both terms and differences
        """)

if __name__ == "__main__":
    main()
