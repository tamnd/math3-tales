---
title: Cái kho dài vô tận
form: 2
quote: "Xưa nay chưa có ai phàn nàn về bức tường phía trong cùng."
by: "Ngọn núi, khi được hỏi về căn phòng cuối"
---

Oliver gọi "Xin chào!" qua cánh cửa cuối cùng của kho tuyết, rồi cả ba người đứng chờ tiếng vọng, chờ đến lúc sữa ấm cả lên. Chẳng có tiếng vọng nào. Muốn có tiếng vọng thì phải có tường, mà căn phòng này không có. Sàn của nó kéo mãi vào lòng núi, về mọi phía. Sau cánh cửa một quãng ngắn là chính giữa một đống tuyết cao $1$ mét, và từ đó đống tuyết thấp dần như nhau theo mọi hướng. Ta gọi điểm chính giữa là $(0;\ 0)$, rồi đo $x$ thẳng về đông và $y$ thẳng về bắc, tính bằng mét. Khi đó tuyết ở chỗ $(x;\ y)$ cao $e^{-x^2-y^2}$ mét.

::: {.verse}
**Gọi vào căn phòng cuối**

| Gọi vào tận cuối căn phòng,
| Chờ nghe vách đá bên trong đáp lời.
| Chắc là vách đá đi chơi,
| Mặc sàn với tuyết tới nơi nào rồi.
|
| Gọi thêm tiếng nữa, khẽ thôi,
| Bóng đêm rộng quá, một đôi tai chờ.
| Tiếng mình từ bấy đến giờ
| Vẫn đi tìm vách, lơ ngơ chưa về.
:::

| Khoảng cách đến chính giữa | 0 m | 1 m | 2 m | 3 m |
|---|---:|---:|---:|---:|
| Chiều cao của tuyết | 1 m | 37 cm | 1,8 cm | 0,12 mm |

Tuyết thấp xuống rất nhanh, nhưng không bao giờ hết. Đi xa đến đâu thì $e^{-x^2-y^2}$ cũng không bằng $0$.

![Hình 1. Đống tuyết trong căn phòng cuối, chiều cao được vẽ phóng to hơn chiều rộng, và mặt sàn nhìn từ trên xuống. Trên mỗi vòng tròn, tuyết cao như nhau.](figs/01-vi.svg)

Oliver đã viết sẵn hóa đơn. Sàn vô tận thì tuyết cũng vô tận, vậy ông bán sữa nợ vô tận ly sữa, và trên tấm bảng đá là một con số $8$ đang nằm ngủ. Ông bán sữa tái mặt, tay bám chặt lấy cái bình. Còn bạn, bạn sẽ đòi bao nhiêu ly? Giá vẫn là một ly cho mười lít tuyết.

## Hàng rào lớn dần

Mọi tổng trong chương này đều cần một cái sàn có kích thước hữu hạn. Vì vậy Alice dựng một hàng rào: một hình vuông chạy từ $-a$ đến $a$ theo cả hai hướng. Phía trong rào là một tích phân bình thường. Sau đó ta dời rào ra xa dần và xem tích phân thay đổi ra sao.

| Hàng rào | $a=1$ | $a=2$ | $a=3$ | $a=4$ |
|---|---:|---:|---:|---:|
| Vuông, cạnh $2a$ | 2,231 | 3,112 | 3,141 | 3,142 |
| Tròn, bán kính $a$ | 1,986 | 3,084 | 3,141 | 3,142 |

(Các số trong bảng là mét khối và đã được tính sẵn.) Không có chiều cao nào âm. Vì thế rào rộng hơn chỉ có thể thêm tuyết, và các số tăng dần. Những con số chỉ biết tăng thì chỉ có hai đường đi: hoặc vượt qua mọi giới hạn, hoặc tiến gần bao nhiêu tùy ý đến một số nhất định. Ở đây chúng dừng chân gần một số. Con số ấy gọi là **tích phân suy rộng** trên cả mặt phẳng:

$$\iint_{\mathbb R^2}f\,dA=\lim_{a\to\infty}\iint_{[-a;a]^2}f\,dA$$

Ký hiệu $\mathbb R^2$ chỉ cả cái sàn vô tận. Nếu các số vượt qua mọi giới hạn, ta nói tích phân bằng vô cực.

"Thế nếu tớ thích rào tròn hơn thì sao?" Oliver hỏi, vì cậu chỉ mang theo một sợi dây.

Thì cậu vẫn được đúng số ấy. Rào tròn bán kính $a$ nằm gọn trong rào vuông, còn rào vuông nằm gọn trong rào tròn bán kính $a\sqrt2$. Vì không có chiều cao nào âm, lượng tuyết trong rào vuông nằm giữa lượng tuyết trong hai rào tròn. Khi cả hai rào tròn cùng tiến đến một số thì rào vuông không còn đường nào khác. Lý do này đúng cho mọi loại rào lớn dần ra khắp mặt sàn, miễn là rào nào của loại này cũng nằm gọn trong một rào đủ lớn của loại kia.

![Hình 2. Rào vuông nằm giữa hai rào tròn. Lượng tuyết bên trong cũng vậy.](figs/02-vi.svg)

## Cắt đống tuyết thành những lát nằm ngang

Con số trong bảng trông rất quen. Để biết chắc, họ lấy con dao dài, và lần này cầm dao nằm ngang. Ở độ cao $z$, dao đi qua đúng những chỗ tuyết cao $z$:

$$e^{-r^2}=z\qquad\text{nên}\qquad r^2=-\ln z$$

Ở đây $r$ là khoảng cách đến chính giữa. Với $z$ từ $0$ đến $1$ thì lôgarit âm, nên $-\ln z$ dương. Lát tuyết là một hình tròn có diện tích $\pi r^2=-\pi\ln z$.

![Hình 3. Ba lát nằm ngang ở độ cao 0,8, 0,5 và 0,1, nhìn từ bên cạnh và nhìn từ trên xuống. Chiều cao được vẽ phóng to hơn chiều rộng.](figs/03-vi.svg)

Như trong Truyện 10.5, thể tích là tích phân của diện tích các lát. Một nguyên hàm của $-\ln z$ là $z-z\ln z$. Tại $z=1$ nguyên hàm này bằng $1$, còn khi $z$ tiến đến $0$ thì nó tiến đến $0$. Do đó

$$\iint_{\mathbb R^2}e^{-x^2-y^2}\,dA=\int_0^1-\pi\ln z\,dz=\pi$$

Cái sàn vô tận chứa $\pi$ mét khối tuyết, khoảng $3142$ lít. Như vậy là $314$ ly sữa và thêm một ngụm nhỏ, phần ngụm nhỏ thì con mèo nhận. Ông bán sữa buông cái bình ra. (Những lát thấp nhất rộng bao nhiêu cũng có. Ai chưa tin chúng thì xem cách tính có hàng rào trong câu hỏi đầu tiên ở cuối truyện.)

## Cạnh của hình vuông

Giờ ta nhìn lại rào vuông. Chiều cao là một tích, $e^{-x^2}\cdot e^{-y^2}$. Trong Truyện 10.4, tích như thế trên một hình hộp trở thành tích của hai tích phân, và ở đây hai tích phân ấy bằng nhau. Vậy lượng tuyết trong rào vuông là $\left(\int_{-a}^ae^{-x^2}\,dx\right)^2$. Khi $a$ lớn dần, bình phương này tiến đến $\pi$. Suy ra

$$\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi\approx1{,}7725$$

Đường cong $e^{-x^2}$ có dáng một cái chuông, và diện tích phía dưới nó từng làm khó người ta rất lâu: không thể viết nguyên hàm của $e^{-x^2}$ bằng các hàm số thường gặp (điều này ta đành tin). Chỉ có một hướng thì ta mắc kẹt. Thêm hướng thứ hai là có hình tròn, và hình tròn mang số $\pi$ tới.

![Hình 4. Cái chuông không bao giờ chạm trục, vậy mà diện tích phía dưới nó vẫn bằng diện tích hình chữ nhật nét đứt.](figs/04-vi.svg)

Người ta cần con số này khi tính xác suất. Kết quả của nhiều lần ném như trong Truyện 10.7 dồn lại thành hình một cái chuông như thế, mà mọi xác suất cộng lại phải bằng $1$. Vì vậy ta chia cái chuông cho $\sqrt\pi$.

## Đống tuyết không có đỉnh

Cũng có khi ngược lại: sàn có chỗ kết thúc, còn chiều cao thì không. Trong Truyện 10.1, chẳng cái nắp nào đậy được lên một đống như vậy. Oliver vẽ hai đống lên bảng đá, cả hai đều nằm trên sàn tròn bán kính $1$ mét. Ở khoảng cách $r$ tính từ chính giữa, một đống cao $\frac1r$ mét, đống kia cao $\frac1{r^2}$ mét. Ở chính giữa, cả hai cao lên không có giới hạn. Ông bán sữa trả nổi tiền cho đống nào?

Con dao lại được cầm nằm ngang. Phía trên độ cao $1$, lát của đống thứ nhất có bán kính $\frac1z$ và diện tích $\frac\pi{z^2}$. Lát của đống thứ hai có bán kính $\frac1{\sqrt z}$ và diện tích $\frac\pi z$. Phía dưới độ cao $1$, lát nào cũng là cả hình tròn.

![Hình 5. Hai đống tuyết nhìn từ bên cạnh, với các lát ở độ cao 1, 2 và 4. Cả hai còn lên cao mãi. Các lát của đống bên phải nhỏ lại quá chậm.](figs/05-vi.svg)

| Cắt ngang ở độ cao | 10 m | 100 m | 1000 m |
|---|---:|---:|---:|
| Tuyết cao $\frac1r$ | 5,97 | 6,25 | 6,28 |
| Tuyết cao $\frac1{r^2}$ | 10,38 | 17,61 | 24,84 |

Hàng thứ nhất tiến đến $\pi+\pi=2\pi$ mét khối. Ở hàng thứ hai, cứ thêm một chữ số $0$ vào độ cao là lại thêm đúng $\pi\ln10\approx7{,}23$ mét khối, cứ thế mãi không dừng. Chẳng có đủ sữa nào cho đống tuyết ấy. Nói chung, tuyết cao $\frac1{r^p}$ trên cái sàn này có thể tích hữu hạn khi và chỉ khi $p<2$.

## Ụ và hố

"Vậy thì sàn vô tận dễ ợt," Oliver nói. "Cứ dựng rào lên rồi chờ."

Nhưng từ nãy đến giờ ta vẫn dùng một điều: không có chiều cao nào âm. Hãy lấy một cái sàn vô tận chia thành những ô vuông $1$ mét vuông, bắt đầu từ một góc rồi kéo mãi về đông và về bắc. Trong mỗi hàng chạy từ tây sang đông có một ụ tuyết $1$ mét khối, và ngay phía đông của ụ là một cái hố thiếu $1$ mét khối. Lên mỗi hàng mới, cả ụ lẫn hố dịch sang đông một ô.

![Hình 6. Mỗi hàng có một ụ (+1) và một hố (−1). Khung viền đậm chứa bốn ụ và ba hố. Khung viền mảnh rộng hơn một ô nên chứa thêm hố thứ tư.](figs/06-vi.svg)

Đếm theo hàng: mỗi hàng được $0$, vậy tất cả là $0$. Đếm theo cột: cột đầu tiên chỉ có một ụ, còn mỗi cột khác có một hố và một ụ. Vậy tất cả là $1$. Rào vuông lúc nào cũng cho $1$, còn rào rộng hơn một ô thì lúc nào cũng cho $0$. Ở đây không phải ta đo sai lượng tuyết. Chẳng có lượng tuyết nào để mà đo cả.

Cách chữa là một câu phải hỏi trước: nếu mỗi hố cũng là một ụ thì được bao nhiêu? Trong ví dụ này thì nhiều vô tận. Nhưng nếu $|f|$ có tích phân hữu hạn thì riêng các ụ và riêng các hố cũng có tích phân hữu hạn. Với hàng rào nào thì mỗi số trong hai số ấy cũng như nhau, và hiệu của chúng cũng vậy.

## Con đường đã đi

![Hình 7. Con đường từ căn phòng không có tiếng vọng đến những ụ và hố.](figs/07-vi.svg)

Ông bán sữa trả tiền, đóng cánh cửa cuối cùng rồi treo con dao lên chiếc đinh cũ. Có điều gì đó vẫn làm ông bận lòng. Đống tuyết thì tròn, các lát của nó cũng tròn, sợi dây của Oliver quay ra một cái rào tròn. Thế mà cả mùa đông, lưới nào cũng có ô vuông, và gặp mép tròn nào ô vuông cũng thò ra ngoài. Ô của lưới nhất định phải vuông sao, hay ta có thể đo theo từng vòng?

## Bí mật toán học

> **Tích phân suy rộng:** cho $f\ge0$ liên tục trên $\mathbb R^2$. Khi đó tích phân trên các hình vuông $[-a;a]^2$ tăng theo $a$, và
>
> $$\iint_{\mathbb R^2}f\,dA=\lim_{a\to\infty}\iint_{[-a;a]^2}f\,dA$$
>
> là một số hoặc bằng vô cực. Dùng những hình tròn có bán kính lớn dần cũng được kết quả ấy.
>
> **Đống tuyết tròn và cái chuông:**
>
> $$\iint_{\mathbb R^2}e^{-x^2-y^2}\,dA=\pi,\qquad\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi$$
>
> **Đống tuyết không có đỉnh:** tích phân của $\frac1{r^p}$ trên hình tròn bán kính $1$ hữu hạn khi và chỉ khi $p<2$, và lúc ấy bằng $\frac{2\pi}{2-p}$.
>
> **Cộng và trừ:** nếu $\iint_{\mathbb R^2}|f|\,dA$ hữu hạn thì $\iint_{\mathbb R^2}f\,dA$ cũng không phụ thuộc vào hàng rào.

Cách đọc các ký hiệu: $\lim_{a\to\infty}$ là số mà các tích phân tiến gần đến bao nhiêu tùy ý khi $a$ đủ lớn. Khoảng cách là $r=\sqrt{x^2+y^2}$. Với đống tuyết không có đỉnh, trước hết ta chừa ra một hình tròn nhỏ quanh chính giữa, rồi cho hình ấy co lại. Phía trên độ cao $1$, các lát có bán kính $z^{-1/p}$ và diện tích $\pi z^{-2/p}$, và $\int_1^\infty z^{-2/p}\,dz$ chỉ hữu hạn khi $\frac2p>1$. Còn $|f|$ là chiều cao khi mỗi hố đã được đổi thành ụ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích phân suy rộng | Hàng rào dời ra xa dần | Đo trên một cái sàn không có chỗ kết thúc |
| Rào tròn hay rào vuông | Hình vuông nằm giữa hai hình tròn | Chọn loại rào dễ tính nhất |
| $\iint e^{-x^2-y^2}\,dA=\pi$ | 314 ly sữa và một ngụm | Diện tích $\sqrt\pi$ dưới cái chuông |
| Chiều cao không bị chặn, $p<2$ | Hai đống tuyết không có đỉnh | Xem các lát có nhỏ lại đủ nhanh không |
| Hỏi $\lvert f\rvert$ trước | Mỗi hàng một ụ và một hố | Biết cộng trừ lẫn lộn có an toàn không |

## Thử nghĩ xem

1. Vì sao ta tin được những lát thấp nhất? Hãy dựng rào tròn bán kính $a$ quanh đống tuyết. Ở sát rào, tuyết cao $h=e^{-a^2}$. Thể tích bên trong rào là bao nhiêu?
2. Nếu đống tuyết hẹp hơn theo hướng bắc nam, với chiều cao $e^{-x^2-4y^2}$ thì sao? Khi ấy có bao nhiêu tuyết?
3. Trên cái sàn gồm mọi điểm có $x\ge1$ và $y\ge1$, tuyết cao $\frac1{x^2y^2}$. Thể tích có hữu hạn không?

::: {.answers}
**Lời giải.** 1. Phía dưới độ cao $h$, lát nào cũng là cả hình tròn có diện tích $\pi a^2$. Phía trên, diện tích là $-\pi\ln z$. Cộng lại được $\pi a^2h+\pi(1-h+h\ln h)$, và vì $\ln h=-a^2$ nên tổng bằng $\pi(1-h)=\pi(1-e^{-a^2})$. Số này tiến đến $\pi$ khi $a$ lớn dần. 2. Ở độ cao $z$, mép của lát là $x^2+(2y)^2=-\ln z$. Đó là hình tròn cũ bị ép còn một nửa bề rộng theo hướng bắc nam, nên lát nào cũng chỉ còn một nửa diện tích. Thể tích là $\frac\pi2$. 3. Có. Với hàng rào đến $a$, thể tích là $\left(\int_1^a\frac{dx}{x^2}\right)^2=(1-\frac1a)^2$, và số này tiến đến $1$.
:::

## Ghi chú lịch sử

**Hiển nhiên như hai lần hai.** William Thomson, về sau là huân tước Kelvin, dạy học ở Glasgow. Có lần đang giảng bài, ông dừng lại ở chữ "nhà toán học" và hỏi sinh viên có biết đó là người thế nào không. Ông bước tới bảng, viết tích phân của cái chuông cùng với giá trị $\sqrt\pi$. Nhà toán học, ông nói, là người thấy điều này hiển nhiên như các anh thấy hai lần hai là bốn. Rồi ông thêm: "Liouville là một nhà toán học", và giảng tiếp. Joseph Liouville là nhà toán học Pháp mà ông từng gặp ở Paris. Trong truyện này, số $\pi$ đến từ những hình tròn trong một đống tuyết.

*Nguồn: S. P. Thompson, The Life of William Thomson, Baron Kelvin of Largs, tập 2, 1910; MacTutor History of Mathematics, "William Thomson (Lord Kelvin)".*

**Xếp riêng từng loại tiền.** Henri Lebesgue lấy chuyện trả nợ để giải thích tích phân mới mà ông đưa ra năm 1902. Ta có thể móc túi, lấy được đồng nào thì trả đồng ấy, theo đúng thứ tự tiền hiện ra. Đó là tích phân Riemann, đi trên sàn hết ô này đến ô khác. Nhưng ta cũng có thể gom những đồng giống nhau lại trước, rồi mới đếm từng loại. "Đây là tích phân của tôi", ông nói. Với mỗi chiều cao, ông hỏi phần sàn có chiều cao ấy lớn bao nhiêu, hơi giống những lát nằm ngang trong truyện này. Tích phân của ông đo được cả đám bụi phân số trong Truyện 10.3, và kết quả là $0$. Còn với người mới học, chính ông khuyên nên bắt đầu từ tích phân Riemann.

*Nguồn: MacTutor History of Mathematics, "Henri Lebesgue: the Scientist, the Professor, the Man".*
