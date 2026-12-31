---
title: Bánh xe kéo bánh xe
form: 2
quote: "Tôi quay vì anh kia quay. Anh kia quay vì chị nọ quay. Có gì xin hỏi con sông, tôi chỉ là bánh nhỏ."
by: "Một bánh răng mười hai răng, khi bị hỏi ai chịu trách nhiệm"
---

Bột đã bò tới giày của Oliver. Một phút trước, đó còn là một tấm bột chữ nhật ngay ngắn trên bàn bếp, ngang $40$ xentimét, dọc $30$, chẳng ai nghĩ lại có thể giở trò như thế. Bà thợ xay móc tấm bột vào một cái khung, và chiếc bánh xe nước mới kéo khung giãn ra: mỗi giây chiều ngang thêm một xentimét, chiều dọc thêm hai. Bà định làm một cái bánh cuộn cho cả làng. Phần Oliver là rắc bột áo: chỗ nào trên bàn sắp bị bột bò tới thì cậu phải rắc trước. Vì vậy cậu cần biết diện tích tấm bột tăng nhanh đến mức nào.

Hai tốc độ thì cậu có rồi, mà diện tích là ngang nhân dọc. Thế là cậu nhân. $1\cdot2=2$, mỗi giây hai xentimét vuông, một nhúm bột áo là đủ. Tấm bột dính vào bàn, rồi dính vào ghế, rồi tìm thấy đôi giày. *Sai ở chỗ nào?*

## Hai dải và một góc

Ta cho tấm bột dừng lại lúc đầu. Diện tích là $40\cdot30=1200$ xentimét vuông. Một giây sau, tấm bột đo được $41$ nhân $32$, tức là $1312$. Diện tích đã tăng $112$ chứ không phải $2$. Hình vẽ cho thấy từng phần ấy ở đâu ra.

![Hình 1. Phần tấm bột có thêm trong một lúc ngắn: một dải ở bên này, một dải ở bên kia và một góc nhỏ. Góc nhỏ được vẽ to hơn thật.](figs/01-vi.svg)

Sau $h$ giây, chiều ngang thêm $h$ xentimét. Phần thêm này là một dải dài $30$, rộng $h$. Chiều dọc thêm $2h$, cho một dải $40$ nhân $2h$. Ở góc giữa hai dải còn một hình chữ nhật bé, $h$ nhân $2h$. Oliver đã tính cái góc và bỏ quên hai dải.

| Thời gian $h$ | Dải thứ nhất | Dải thứ hai | Góc | Tất cả, chia cho $h$ |
|---|---:|---:|---:|---:|
| 1 giây | 30 | 80 | 2 | 112 |
| 1 phần mười | 3 | 8 | 0,02 | 110,2 |
| 1 phần trăm | 0,3 | 0,8 | 0,0002 | 110,02 |

Khi $h$ nhỏ đi mười lần thì mỗi dải cũng nhỏ đi mười lần, còn cái góc nhỏ đi tới một trăm lần. Vì thế khi $h\to0$, cái góc biến mất, hai dải ở lại: mỗi giây $30\cdot1+40\cdot2=110$ xentimét vuông. Đây là **quy tắc đạo hàm của tích**. Mỗi cạnh dài thêm bao nhiêu, phần thêm ấy trải suốt cạnh kia:

$$(f\cdot g)'=f'\cdot g+f\cdot g'.$$

Quy tắc đúng cho mọi cặp hàm số có đạo hàm tại $a$. Chia cho $h$ xong, hai dải là $\frac{f(a+h)-f(a)}h\cdot g(a)$ và $f(a)\cdot\frac{g(a+h)-g(a)}h$, tiến tới đúng hai số hạng trong quy tắc. Cái góc chia cho $h$ là tỉ số thứ nhất nhân với độ thay đổi $g(a+h)-g(a)$. Tỉ số ấy tiến tới $f'(a)$, còn độ thay đổi tiến về $0$, vì theo Chương 7.3, hàm số có đạo hàm thì liên tục. Cái góc vì thế tiến về $0$. Nếu một cạnh ngắn lại thì đạo hàm của cạnh ấy âm, và dải tương ứng bị trừ đi.

Tổng thì dễ hơn. Hai phễu cùng đổ bột vào một thùng thì hai tốc độ cộng lại: $(f+g)'=f'+g'$. Cho một phễu chảy mạnh gấp ba thì tốc độ cũng gấp ba: $(c\,f)'=c\,f'$ với mỗi hằng số $c$.

::: {.verse}
**Một nhúm bột áo**

| Một nhân hai nhẩm ra hai,
| Rắc cho một nhúm, đứng oai cạnh bàn.
| Hai bên hai dải bò lan,
| Dải ngang dải dọc lấn tràn tới chân.
| Chỉ lo cái góc một phân,
| Cậu đi giày bột, một lần nhớ lâu.
:::

## Tấm bột mỏng đi

Có $2400$ xentimét khối bột, và con số này không đổi. Trải ra $1200$ xentimét vuông thì bột dày $2$ xentimét. Bột mỏng đi nhanh đến mức nào? Bề dày là $\frac{2400}g$, trong đó $g$ là diện tích, nên ta cần đạo hàm của $\frac1g$. Lấy độ thay đổi rồi quy đồng mẫu số:

$$\frac1{g(a+h)}-\frac1{g(a)}=-\frac{g(a+h)-g(a)}{g(a+h)\,g(a)}.$$

Chia cho $h$. Trên tử hiện ra tỉ sai phân của $g$, dưới mẫu $g(a+h)$ tiến tới $g(a)$, cũng vì $g$ liên tục. Kết quả là

$$\left(\frac1g\right)'=-\frac{g'}{g^2}.$$

Với tấm bột, ta được $-2400\cdot\frac{110}{1200^2}$, khoảng $-0{,}18$. Mỗi giây bột mỏng đi gần hai milimét. Dấu trừ cho biết bề dày giảm, còn bình phương dưới mẫu cho biết bột đã trải rộng thì mỏng đi chậm hơn.

![Hình 2. Bề dày của 2400 xentimét khối bột, phụ thuộc vào diện tích. Độ dốc tại 1200 là −1/600: diện tích thêm một xentimét vuông thì bề dày thay đổi chừng ấy xentimét. Mỗi giây thêm 110 xentimét vuông, nên mỗi giây bề dày thay đổi −0,18 xentimét như trong bài.](figs/02-vi.svg)

Nếu số ở trên cũng thay đổi, vì có người ném thêm bột vào chẳng hạn, thì $\frac fg$ là tích của $f$ và $\frac1g$, và ta dùng quy tắc của tích:

$$\left(\frac fg\right)'=f'\cdot\frac1g+f\cdot\left(-\frac{g'}{g^2}\right)=\frac{f'g-fg'}{g^2}.$$

Ở bước cuối, số hạng đầu được nhân cả tử và mẫu với $g$. Tại chính điểm đang xét, $g$ không được bằng $0$.

## Thêm một thừa số

Quy tắc của tích dùng đi dùng lại cũng được. $x^2$ là $x\cdot x$, mỗi thừa số có đạo hàm $1$, nên ta được $1\cdot x+x\cdot1=2x$. Muốn có $x^3$, ta thêm một thừa số: $(x^2\cdot x)'=2x\cdot x+x^2\cdot1=3x^2$. Thêm thừa số nữa thì được $4x^3$. Mỗi lần, các số hạng cũ đều nhân thêm một $x$, và một số hạng mới góp vào. Như vậy, với mỗi số nguyên $n\ge1$ ta có

$$(x^n)'=n\,x^{n-1}.$$

![Hình 3. Khối lập phương lớn lên ở ba mặt cùng lúc. Mỗi mặt có diện tích x², nên đạo hàm của x³ là 3x².](figs/03-vi.svg)

Cùng với tổng và hằng số nhân, quy tắc này cho đạo hàm của mọi đa thức, tính từng số hạng một. Chẳng hạn $x^3-5x^2+7x$ có đạo hàm $3x^2-10x+7$. Với đa thức, chẳng ai còn cần đến bảng thời gian ngắn dần nữa.

## Bốn nhân ba

Sau vách bếp là dãy bánh răng. Trên trục bánh xe nước có một bánh $48$ răng. Bánh này kéo một bánh nhỏ $12$ răng, nên bánh nhỏ quay nhanh gấp $4$. Trên trục của bánh nhỏ có một bánh $36$ răng, kéo một bánh $12$ răng khác, là bánh gắn với cối đá. Bánh cuối cùng này lại quay nhanh gấp $3$ nữa. Con mèo Euclid nằm trên nắp hòm gỗ đậy cối. Bánh xe nước quay một vòng thì cối đá dưới bụng mèo quay $4\cdot3=12$ vòng.

![Hình 4. Từ bánh xe nước tới cối đá. Số ghi trên mỗi bánh là số răng. Hai tỉ số truyền 4 và 3 nhân với nhau.](figs/04-vi.svg)

Không thể là $4+3$ được, vì qua cặp thứ hai, *mỗi* vòng trong bốn vòng ấy lại thành ba. Các số $4$ và $3$ gọi là **tỉ số truyền**. Xe đạp cũng vậy: $44$ răng ở đĩa trước và $11$ răng ở líp sau thì mỗi vòng đạp cho $4$ vòng bánh xe. Mỗi vòng bánh xe đi $2{,}1$ mét, nên mỗi vòng đạp đi được $8{,}4$ mét.

Với bánh tròn, tỉ số truyền lúc nào cũng như nhau. Nhưng bà thợ xay còn hai cặp bánh kéo cái sàng, có hình vỏ ốc sên, chỗ hẹp chỗ rộng. Mỗi trục trong ba trục mang một cái kim trên mặt số như đồng hồ, cho biết trục đã quay tới đâu. Khi kim thứ nhất chỉ $x$ thì kim thứ hai chỉ $y=x^2$. Khi kim thứ hai chỉ $y$ thì kim thứ ba chỉ $y^3$. Bây giờ tỉ số truyền phụ thuộc vào vị trí của kim. Khi kim thứ nhất chỉ $1$, cặp thứ nhất có tỉ số $2x=2$. Lúc ấy kim thứ hai cũng chỉ $1$, và tại đó cặp thứ hai có tỉ số $3y^2=3$. Cả dãy có tỉ số $6$ không?

| Kim thứ nhất | Kim thứ hai | Kim thứ ba | Độ thay đổi của kim ba chia cho độ thay đổi của kim một |
|---:|---:|---:|---:|
| 1,1 | 1,21 | 1,771561 | 7,716 |
| 1,01 | 1,0201 | 1,061520 | 6,152 |
| 1,001 | 1,002001 | 1,006015 | 6,015 |

![Hình 5. Một mẩu dài một phần mười bị kéo giãn hai lần: lần đầu dài gấp 2,1, lần sau lại gấp 3,7. Mẩu càng ngắn thì hai con số ấy càng gần 2 và 3.](figs/05-vi.svg)

Cột cuối tiến tới $6$. Đây là **quy tắc đạo hàm của hàm hợp**: hàm số nằm trong hàm số thì các đạo hàm nhân với nhau. Nhưng phải để ý điểm lấy đạo hàm. Oliver thử tại $x=2$, lấy cả hai tỉ số ở đó, $2\cdot2=4$ và $3\cdot2^2=12$, rồi được $48$. Thế mà kim thứ ba chỉ $(x^2)^3=x^6$, có đạo hàm $6\cdot2^5=192$. Hỏng ở đâu? Khi kim thứ nhất chỉ $2$ thì kim thứ hai chỉ $4$. Tại đó cặp thứ hai có tỉ số $3\cdot4^2=48$, và $4\cdot48=192$. Tỉ số của cặp nào thì tính tại vị trí của kim dẫn cặp ấy:

$$\bigl(f(g(x))\bigr)'=f'(g(x))\cdot g'(x).$$

## Khi bánh giữa đứng yên

Vì sao lúc nào cũng thế? Ai cũng muốn viết tỉ số của cả dãy thành tích của hai tỉ số, rồi giản ước độ thay đổi của bánh giữa. Nhưng bánh giữa có thể đứng yên trong khi bánh đầu vẫn quay. Khi ấy độ thay đổi bằng $0$, và ta đã chia cho $0$. Vệt chân con mọt ở Chương 7.3 thậm chí cứ đi qua mức cũ hết lần này đến lần khác trên đường tiến về cái đinh.

Lúc này sợi chỉ của Chương 7.2 giúp được. Cho kim giữa chỉ $b=g(a)$. Ghim cái đinh vào đồ thị của hàm số bên ngoài $f$ tại $b$, và gọi $q(y)$ là độ dốc của sợi chỉ căng từ đó đến điểm $y$. Khi đó

$$f(y)-f(b)=q(y)\,(y-b).$$

Khi $y$ tiến tới $b$, các độ dốc này tiến tới $f'(b)$, vì đạo hàm chính là như thế. Ta đặt $q(b)=f'(b)$, và thế là $q$ liên tục tại $b$. Hệ thức đúng cả khi $y=b$, vì khi ấy hai vế đều bằng $0$. Giờ ta thay $y=g(x)$ rồi chia cho $x-a$, là số khác $0$:

$$\frac{f(g(x))-f(g(a))}{x-a}=q(g(x))\cdot\frac{g(x)-g(a)}{x-a}.$$

Khi $x$ tiến tới $a$ thì $g(x)$ tiến tới $b$, vì $g$ liên tục. Thừa số thứ nhất do đó tiến tới $q(b)=f'(b)$, thừa số thứ hai tiến tới $g'(a)$. Không phải giản ước gì cả, và bánh giữa muốn đứng yên bao lâu cũng được.

Quy tắc này dùng để làm gì? Hàm số $(1+x^2)^{10}$ mà nhân ra thì thành đa thức có mười một số hạng. Với quy tắc của hàm hợp, ta nhìn từ ngoài vào: bên ngoài là lũy thừa bậc mười, bên trong là $1+x^2$. Đạo hàm là $10\,(1+x^2)^9\cdot2x$.

## Con đường đã đi

![Hình 6. Các quy tắc trong bếp và trong dãy bánh răng.](figs/06-vi.svg)

::: {.verse}
**Dưới bụng mèo**

| Nước đẩy bánh xe lớn,
| Bánh nhỏ lật đật theo.
| Cối đá quay sau rốt,
| Trên cối có con mèo.
|
| Gấp bốn, lại gấp ba,
| Răng gỗ chẳng đếm sai.
| Bánh lớn vừa một vòng,
| Cối đủ vòng mười hai.
:::

Phải lấy dao gỡ Oliver ra khỏi tấm bột, rồi cả làng ăn sạch chiếc bánh, chỉ chừa đôi giày. Chỉ có bà thợ xay là chưa vừa ý. "Giờ tôi biết bánh xe quay một vòng thì cối quay mấy vòng," bà nói. "Nhưng tôi bán bột. Tôi biết mình cần bao nhiêu bột, và muốn biết làm chừng ấy thì tôi mất bao lâu." Vẫn là cỗ máy ấy, chỉ đọc từ đầu bên kia. Đọc ngược thì một tốc độ sẽ thành ra thế nào?

## Bí mật toán học

> **Các quy tắc.** Cho $f$ và $g$ khả vi tại $a$, và $c$ là hằng số. Khi đó tại $a$
> $$(f+g)'=f'+g',\qquad(c\,f)'=c\,f',\qquad(f\,g)'=f'g+f\,g',$$
> và nếu $g(a)\ne0$ thì
> $$\left(\frac fg\right)'=\frac{f'g-f\,g'}{g^2}.$$
>
> **Quy tắc lũy thừa.** $(x^n)'=n\,x^{n-1}$ với mỗi số nguyên $n\ge1$.
>
> **Quy tắc đạo hàm của hàm hợp.** Nếu $g$ khả vi tại $a$ và $f$ khả vi tại $g(a)$ thì $f(g(x))$ khả vi tại $a$, và
> $$\bigl(f\circ g\bigr)'(a)=f'\bigl(g(a)\bigr)\cdot g'(a).$$

Ký hiệu $f\circ g$ nghĩa là "$g$ trước, $f$ sau", nên phải đọc từ phải sang. Đặt $u=g(x)$ và $y=f(u)$, người ta còn viết $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$. Trông như thể $du$ được giản ước. Cách viết ấy giúp ta nhớ, còn chứng minh thì đi đường khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đạo hàm của tích | Hai dải, và một góc biến mất | Diện tích, và mọi thứ kiểu "cái này nhân cái kia" |
| $\left(\frac1g\right)'$ | Tấm bột mỏng dần | Thương, kiểu "cái này trên mỗi cái kia" |
| Quy tắc lũy thừa | Khối lập phương lớn lên ở ba mặt | Mọi đa thức, từng số hạng một |
| Đạo hàm của hàm hợp | Dãy bánh răng dưới bụng mèo | Hàm số nằm trong hàm số |
| Chứng minh của quy tắc ấy | Bánh giữa đứng yên | Nhắc ta đừng giản ước số không |

## Thử nghĩ xem

1. Về $f\cdot g$, giờ Oliver nói: "Sau một giây cái góc đâu có bằng $0$, vậy quy tắc của tích chỉ gần đúng thôi." Bạn trả lời thế nào?
2. Tìm đạo hàm của $\frac{x^2}{x+1}$. Đạo hàm ấy bằng bao nhiêu tại $1$?
3. Tìm đạo hàm của $(2x+1)^5$ tại $1$. Đạo hàm của hàm bên ngoài được lấy tại điểm nào?

::: {.answers}
**Lời giải.** 1. Đạo hàm không phải là phần tăng trong một giây. Đạo hàm là giới hạn của các tỉ số, và trong đó cái góc góp phần $2h$, tiến về $0$. Với tốc độ ở đúng thời điểm ấy, quy tắc đúng tuyệt đối. Với phần tăng trong cả một giây, quy tắc cho một ước lượng, như ở Chương 7.2. 2. $\frac{2x\,(x+1)-x^2\cdot1}{(x+1)^2}=\frac{x^2+2x}{(x+1)^2}$, và tại $1$ giá trị này là $\frac34$. Điểm $-1$ bị loại. 3. Hàm bên trong có giá trị $3$ tại $1$, nên đạo hàm của hàm bên ngoài được lấy tại $3$: $5\cdot3^4\cdot2=810$.
:::

## Ghi chú lịch sử

**Cối xay của Vitruvius.** Trong cuốn thứ mười của bộ sách về kiến trúc, Vitruvius, một người La Mã, tả một cối xay chạy bằng sức nước. Dòng sông đẩy các cánh của một bánh xe. Trên trục bánh xe có một cái trống có răng, dựng đứng như chính bánh xe. Bên cạnh là một cái trống có răng thứ hai, nhỏ hơn, gắn với cối đá. Phía trên treo một cái phễu để đổ hạt xuống. Như vậy, vòng quay của dòng sông đi qua những chiếc răng, từ trống này sang trống kia, cho tới chỗ có bột. Mỗi cặp trống như thế có một tỉ số truyền, và muốn tìm tỉ số ấy thì đếm răng.

*Nguồn: Vitruvius, "The Ten Books on Architecture", bản dịch của M. H. Morgan, Quyển X, Chương V, Project Gutenberg.*

**Quy tắc không kèm lý do.** Trong một bản thảo ngày 21 tháng 11 năm 1675, Gottfried Wilhelm Leibniz ghi lại quy tắc đạo hàm của tích. Mùa thu năm sau, ông có quy tắc cho lũy thừa, kể cả khi số mũ là phân số. Năm 1684, ông in các quy tắc cho lũy thừa, tích và thương trên tạp chí Acta Eruditorum, nhưng không kèm chứng minh. Jacob Bernoulli gọi bài ấy là một câu đố hơn là một lời giải thích. Chữ $d$ trong bài đến nay vẫn dùng, như trong $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gottfried Wilhelm von Leibniz", MacTutor.*
