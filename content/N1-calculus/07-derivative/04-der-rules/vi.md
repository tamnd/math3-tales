---
title: Bánh xe kéo bánh xe
form: 2
quote: "Tôi quay vì anh kia quay. Anh kia quay vì chị nọ quay. Có gì xin hỏi con sông, tôi chỉ là bánh nhỏ."
by: "Một bánh răng mười hai răng, khi bị hỏi ai chịu trách nhiệm"
---

Bột đã bò tới giày của Oliver. Một phút trước, đó còn là một tấm bột chữ nhật ngay ngắn trên bàn bếp, rộng $40$ xentimét, dài $30$, chẳng ai nghĩ lại có thể giở trò như thế. Bà thợ xay móc tấm bột vào một cái khung, và chiếc bánh xe nước mới kéo khung giãn ra: mỗi giây chiều rộng thêm một xentimét, chiều dài thêm hai. Bà định làm một cái bánh cuộn cho cả làng. Phần Oliver là rắc bột áo: chỗ nào trên bàn sắp bị bột bò tới thì cậu phải rắc trước. Vì vậy cậu cần biết diện tích tấm bột tăng nhanh đến mức nào.

Hai tốc độ thì cậu có rồi, mà diện tích là rộng nhân dài. Thế là cậu nhân. $1\cdot2=2$, mỗi giây hai xentimét vuông, một nhúm bột áo là đủ. Tấm bột dính vào bàn, rồi dính vào ghế, rồi tìm thấy đôi giày. *Sai ở chỗ nào?*

## Hai dải và một góc

Ta cho tấm bột dừng lại lúc đầu. Diện tích là $40\cdot30=1200$ xentimét vuông. Một giây sau, tấm bột đo được $41$ nhân $32$, tức là $1312$. Diện tích đã tăng $112$ chứ không phải $2$. Hình vẽ cho thấy từng phần ấy ở đâu ra.

![Hình 1. Phần tấm bột có thêm trong một lúc ngắn: một dải ở bên này, một dải ở bên kia và một góc nhỏ. Góc nhỏ được vẽ to hơn thật.](figs/01-vi.svg)

Sau $h$ giây, chiều rộng thêm $h$ xentimét. Phần thêm này là một dải dài $30$, rộng $h$. Chiều dài thêm $2h$, cho một dải $40$ nhân $2h$. Ở góc giữa hai dải còn một hình chữ nhật bé, $h$ nhân $2h$. Oliver đã tính cái góc và bỏ quên hai dải.

| Thời gian $h$ | Dải thứ nhất | Dải thứ hai | Góc | Tất cả, chia cho $h$ |
|---|---:|---:|---:|---:|
| 1 giây | 30 | 80 | 2 | 112 |
| 1 phần mười | 3 | 8 | 0,02 | 110,2 |
| 1 phần trăm | 0,3 | 0,8 | 0,0002 | 110,02 |

Khi $h$ nhỏ đi mười lần thì mỗi dải cũng nhỏ đi mười lần, còn cái góc nhỏ đi tới một trăm lần. Vì thế trong giới hạn, góc biến mất, hai dải ở lại: mỗi giây $30\cdot1+40\cdot2=110$ xentimét vuông. Đây là **quy tắc đạo hàm của tích**. Cạnh nào cũng lớn lên dọc theo toàn bộ cạnh kia:

$$(f\cdot g)'=f'\cdot g+f\cdot g'.$$

Quy tắc đúng cho mọi cặp hàm số có đạo hàm tại $a$. Chia cho $h$ xong, hai dải là $\frac{f(a+h)-f(a)}h\cdot g(a)$ và $f(a)\cdot\frac{g(a+h)-g(a)}h$, dần tới đúng hai số hạng trong quy tắc. Cái góc chia cho $h$ là tỉ số thứ nhất nhân với độ thay đổi $g(a+h)-g(a)$. Tỉ số dần tới $f'(a)$, còn độ thay đổi dần tới $0$, vì theo Chương 7.3, hàm số có đạo hàm thì không có bước nhảy. Vậy cái góc dần tới $0$.

Tổng thì dễ hơn. Hai phễu cùng đổ bột vào một thùng thì hai tốc độ cộng lại: $(f+g)'=f'+g'$. Một phễu được làm cho chảy mạnh gấp ba thì tốc độ cũng gấp ba: $(c\,f)'=c\,f'$ với mỗi số cố định $c$.

::: {.verse}
**Một nhúm bột áo**

| Một nhân hai nhẩm ra hai,
| Cậu bưng một nhúm, đứng oai cạnh bàn.
| Hai bên hai dải bò lan,
| Dải ngang dải dọc lấn tràn tới chân.
| Góc kia nhỏ xíu chẳng cần,
| Cậu đi giày bột, một lần nhớ lâu.
:::

## Tấm bột mỏng đi

Có $2400$ xentimét khối bột, và con số này không đổi. Trải ra $1200$ xentimét vuông thì bột dày $2$ xentimét. Bột mỏng đi nhanh đến mức nào? Bề dày là $\frac{2400}g$, trong đó $g$ là diện tích. Vậy ta cần đạo hàm của $\frac1g$. Độ thay đổi của hàm này quy đồng mẫu được:

$$\frac1{g(a+h)}-\frac1{g(a)}=-\frac{g(a+h)-g(a)}{g(a+h)\,g(a)}.$$

Chia cho $h$. Trên tử hiện ra tỉ sai phân của $g$, dưới mẫu $g(a+h)$ dần tới $g(a)$, cũng vì $g$ không có bước nhảy. Vậy

$$\left(\frac1g\right)'=-\frac{g'}{g^2}.$$

Với tấm bột, ta được $-2400\cdot\frac{110}{1200^2}$, khoảng $-0{,}18$. Mỗi giây bột mỏng đi gần hai milimét. Dấu trừ cho biết bề dày giảm, còn bình phương dưới mẫu cho biết bột đã trải rộng thì mỏng đi chậm hơn.

![Hình 2. Bề dày của 2400 xentimét khối bột, phụ thuộc vào diện tích. Tiếp tuyến ở 1200 dốc xuống thoai thoải, còn về bên trái, chỗ tấm bột còn nhỏ, đường cong rất dốc.](figs/02-vi.svg)

Nếu số ở trên cũng thay đổi, vì có người ném thêm bột vào chẳng hạn, thì $\frac fg$ là tích của $f$ và $\frac1g$, và quy tắc của tích lo nốt phần còn lại:

$$\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}.$$

Tại chính chỗ đang xét, $g$ không được bằng $0$. Tấm bột không có diện tích thì cũng không có bề dày.

## Thêm một thừa số

Quy tắc của tích dùng đi dùng lại cũng được. $x^2$ là $x\cdot x$, mỗi thừa số có đạo hàm $1$, nên ta được $1\cdot x+x\cdot1=2x$. Muốn có $x^3$, ta thêm một thừa số: $(x^2\cdot x)'=2x\cdot x+x^2\cdot1=3x^2$. Thêm thừa số nữa thì được $4x^3$. Mỗi lần, các số hạng cũ đều nhân thêm một $x$, và một số hạng mới góp vào. Vậy với mỗi số nguyên $n\ge1$

$$(x^n)'=n\,x^{n-1}.$$

![Hình 3. Khối lập phương lớn lên ở ba mặt cùng lúc. Mỗi mặt có diện tích x², nên đạo hàm của x³ là 3x².](figs/03-vi.svg)

Cùng với tổng và thừa số cố định, quy tắc này cho đạo hàm của mọi đa thức, tính từng số hạng một. Chẳng hạn $x^3-5x^2+7x$ có đạo hàm $3x^2-10x+7$. Không cần bảng thời gian ngắn dần nữa. Bảng ấy đã làm xong việc, một lần cho mọi hàm số.

## Bốn nhân ba

Sau vách bếp là dãy bánh răng. Trên trục bánh xe nước có một bánh $48$ răng. Bánh này kéo một bánh nhỏ $12$ răng, nên bánh nhỏ quay nhanh gấp $4$. Trên trục của bánh nhỏ có một bánh $36$ răng, kéo một bánh $12$ răng khác, là bánh gắn với cối đá. Bánh cuối cùng này lại quay nhanh gấp $3$ nữa. Con mèo Euclid nằm trên nắp hòm gỗ đậy cối. Bánh xe nước quay một vòng thì cối đá dưới bụng mèo quay $4\cdot3=12$ vòng.

![Hình 4. Từ bánh xe nước tới cối đá. Hai thừa số 4 và 3 nhân với nhau.](figs/04-vi.svg)

Không thể là $4+3$ được, vì cặp thứ hai lấy *mỗi* vòng trong bốn vòng kia mà làm thành ba. Xe đạp cũng vậy: $44$ răng ở đĩa trước và $11$ răng ở líp sau thì mỗi vòng đạp cho $4$ vòng bánh xe. Mỗi vòng bánh xe đi $2{,}1$ mét, nên mỗi vòng đạp đi được $8{,}4$ mét.

Với bánh tròn, chỗ nào thừa số cũng như nhau. Nhưng bà thợ xay còn hai bánh kéo cái sàng, có hình vỏ ốc sên, chỗ hẹp chỗ rộng. Khi trục thứ nhất ở $x$ thì trục thứ hai ở $y=x^2$. Khi trục thứ hai ở $y$ thì trục thứ ba ở $y^3$. Bây giờ thừa số phụ thuộc vào chỗ đang đứng. Tại $x=1$, cặp thứ nhất có thừa số $2x=2$. Lúc ấy trục thứ hai cũng ở $1$, và tại đó cặp thứ hai có thừa số $3y^2=3$. Cả dãy có thừa số $6$ không?

| Trục thứ nhất | Trục thứ hai | Trục thứ ba | Độ thay đổi của trục ba, chia cho của trục một |
|---:|---:|---:|---:|
| 1,1 | 1,21 | 1,7716 | 7,716 |
| 1,01 | 1,0201 | 1,0615 | 6,152 |
| 1,001 | 1,002001 | 1,0060 | 6,015 |

![Hình 5. Một mẩu dài một phần mười bị kéo giãn hai lần: lần đầu dài khoảng gấp đôi, lần sau lại khoảng gấp ba. Mẩu càng ngắn thì chữ "khoảng" càng gần đúng.](figs/05-vi.svg)

Tỉ số dần tới $6$. Đây là **quy tắc đạo hàm của hàm hợp**: hàm số nằm trong hàm số thì các thừa số nhân với nhau. Nhưng phải để ý chỗ lấy đạo hàm. Oliver thử tại $x=2$, lấy cả hai thừa số ở đó, $2\cdot2=4$ và $3\cdot2^2=12$, rồi được $48$. Thế mà trục thứ ba ở $(x^2)^3=x^6$, có đạo hàm $6\cdot2^5=192$. Hỏng ở đâu? Khi trục thứ nhất ở $2$ thì trục thứ hai ở $4$. Thừa số của trục này là $3\cdot4^2=48$, và $4\cdot48=192$. Mỗi thừa số được lấy ở chỗ bánh xe của mình đang đứng:

$$\bigl(f(g(x))\bigr)'=f'(g(x))\cdot g'(x).$$

## Khi bánh giữa đứng yên

Vì sao lúc nào cũng thế? Ai cũng muốn viết tỉ số của cả dãy thành tích của hai tỉ số, rồi giản ước độ thay đổi của bánh giữa. Nhưng bánh giữa có thể đứng yên trong khi bánh đầu vẫn quay. Khi ấy độ thay đổi bằng $0$, và ta đã chia cho $0$. Cây kim rung của Chương 7.3 thậm chí cứ đi qua mức cũ hết lần này đến lần khác trên đường tiến về bản lề.

Lúc này sợi chỉ của Chương 7.2 giúp được. Cho bánh giữa ở $b=g(a)$. Với hàm số bên ngoài, ta có độ dốc $q(y)$ của sợi chỉ căng từ điểm $b$, và

$$f(y)-f(b)=q(y)\,(y-b).$$

Hệ thức đúng cả khi $y=b$, vì khi ấy chỉ nói rằng $0=0$. Còn $q$ thì không có bước nhảy tại $b$, và có giá trị $f'(b)$ tại đó. Giờ ta thay $y=g(x)$ rồi chia cho $x-a$, là số khác $0$:

$$\frac{f(g(x))-f(g(a))}{x-a}=q(g(x))\cdot\frac{g(x)-g(a)}{x-a}.$$

Khi $x$ dần tới $a$ thì $g(x)$ dần tới $b$, vì $g$ không có bước nhảy. Vậy thừa số thứ nhất dần tới $q(b)=f'(b)$, thừa số thứ hai dần tới $g'(a)$. Không phải giản ước gì cả, và bánh giữa muốn đứng yên bao lâu cũng được.

Quy tắc này dùng để làm gì? Hàm số $(1+x^2)^{10}$ mà nhân ra thì thành đa thức có mười một số hạng. Với quy tắc của hàm hợp, ta nhìn từ ngoài vào: bên ngoài là lũy thừa bậc mười, bên trong là $1+x^2$. Vậy đạo hàm là $10\,(1+x^2)^9\cdot2x$.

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
| Bánh lớn xong một lượt,
| Cối xong lượt mười hai.
:::

Người ta cắt Oliver ra khỏi tấm bột, và chiếc bánh cuộn được ăn hết, trừ đôi giày. Chỉ có bà thợ xay là chưa vừa ý. "Giờ tôi biết bánh xe quay một vòng thì cối quay mấy vòng," bà nói. "Nhưng tôi bán bột. Tôi biết mình cần bao nhiêu bột, và muốn biết chừng ấy tốn của tôi bao nhiêu thời gian." Vẫn là cỗ máy ấy, chỉ đọc từ đầu bên kia. Đọc ngược thì một tốc độ sẽ thành ra thế nào?

## Bí mật toán học

> **Các quy tắc.** Cho $f$ và $g$ khả vi tại $a$, và $c$ là một số. Khi đó tại $a$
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
3. Tìm đạo hàm của $(2x+1)^5$ tại $1$. Đạo hàm của hàm bên ngoài được lấy ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Đạo hàm không phải là phần tăng trong một giây. Đạo hàm là giới hạn của các tỉ số, và trong đó cái góc góp phần $2h$, dần tới $0$. Với tốc độ ở đúng khoảnh khắc ấy, quy tắc đúng tuyệt đối. Với phần tăng trong cả một giây, quy tắc cho một ước lượng, như ở Chương 7.2. 2. $\frac{2x\,(x+1)-x^2\cdot1}{(x+1)^2}=\frac{x^2+2x}{(x+1)^2}$, và tại $1$ giá trị này là $\frac34$. Chỗ $-1$ bị loại. 3. Hàm bên trong có giá trị $3$ tại $1$, nên đạo hàm của hàm bên ngoài được lấy ở $3$: $5\cdot3^4\cdot2=810$.
:::

## Ghi chú lịch sử

**Cối xay của Vitruvius.** Trong cuốn thứ mười của bộ sách về kiến trúc, Vitruvius, một người La Mã, tả một cối xay chạy bằng sức nước. Dòng sông đẩy các cánh của một bánh xe. Trên trục bánh xe có một cái trống có răng, dựng đứng như chính bánh xe. Bên cạnh là một cái trống có răng thứ hai, nhỏ hơn, gắn với cối đá. Phía trên treo một cái phễu để đổ hạt xuống. Như vậy, vòng quay của dòng sông đi qua những chiếc răng, từ trống này sang trống kia, cho tới chỗ có bột. Mỗi cặp trống như thế cho một thừa số, và muốn tìm thừa số ấy thì đếm răng.

*Nguồn: Vitruvius, "The Ten Books on Architecture", bản dịch của M. H. Morgan, Quyển X, Chương V, Project Gutenberg.*

**Quy tắc không kèm lý do.** Trong một bản thảo ngày 21 tháng 11 năm 1675, Gottfried Wilhelm Leibniz ghi lại quy tắc đạo hàm của tích. Mùa thu năm sau, ông có quy tắc cho lũy thừa, kể cả khi số mũ là phân số. Năm 1684, ông in các quy tắc cho lũy thừa, tích và thương trên tạp chí Acta Eruditorum, nhưng không kèm chứng minh. Jacob Bernoulli gọi bài ấy là một câu đố hơn là một lời giải thích. Chữ $d$ trong bài đến nay vẫn dùng: trong $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$, chữ ấy xuất hiện sáu lần.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gottfried Wilhelm von Leibniz", MacTutor.*
