---
title: Trả tiền hai lần cho một chỗ
form: 2
quote: "Vòng thứ hai tôi chẳng gặp ai ngoài mấy dấu chân của chính mình, mà chúng lại đi cùng đường với tôi."
by: "Oliver, viết ở mặt sau một tờ hóa đơn"
---

Sáng hôm sau, trên bàn trong căn nhà gỗ có một tờ hóa đơn. Oliver dậy thật sớm, quét sạch tuyết trên cái ao tròn trước cửa, và bây giờ cậu xin trả công cho $628$ mét vuông. Người đo băng đeo kính vào. Cái ao này bác biết rõ. Từ giữa ao ra bờ, phía nào cũng $10$ mét, nên diện tích ao là $\pi\cdot10^2$ mét vuông, khoảng $314$. Chính bác vẫn lấy tiền thuê theo con số ấy.

"Cháu tính theo đúng quy tắc của bác mà," Oliver nói, hơi tủi thân. "Quy tắc trong cuốn sổ, chỗ nói về lưới cong ấy."

Cuốn sổ được đem ra. Quy tắc nằm đó, và Oliver cộng không sai chỗ nào. Vậy mà cái ao bị tính tiền hai lần. Hoặc là quy tắc sai, hoặc trong đó có một từ mà Oliver chưa đọc tới. Muốn tìm ra, phải lên tận vách đá, nơi các vết nứt uốn cong, và học lại quy tắc ấy từ đầu.

## Tấm lưới mỗi chỗ một khác

Trên ấy, khoảnh băng nằm giữa bốn lá cờ có các cạnh cong. Trong sổ có quy tắc của nó, nhưng viết theo chiều ngược với hôm qua: bắt đầu từ hai con số $u$ và $v$ trên cờ, rồi cho biết phải đi về phía đông $x$ mét và về phía bắc $y$ mét.

$$x=u^2-v^2,\qquad y=2uv$$

Khoảnh băng ứng với $u$ từ $1$ đến $2$ và $v$ từ $0$ đến $1$. Trên giấy, đó là một ô vuông cạnh $1$. Trên băng, bốn góc của nó nằm ở những chỗ sau:

| Góc | $u$ | $v$ | $x=u^2-v^2$ | $y=2uv$ |
|---|---:|---:|---:|---:|
| A | 1 | 0 | 1 | 0 |
| B | 2 | 0 | 4 | 0 |
| C | 2 | 1 | 3 | 4 |
| D | 1 | 1 | 0 | 2 |

Chỉ nhìn mép thì chưa biết bên trong ra sao. Vì thế Alice vẽ thêm những đường nằm giữa. Mảnh nằm giữa hai đường kề nhau của mỗi loại gọi là một **mắt lưới**, như ở tấm lưới đánh cá.

![Hình 1. Mười sáu ô vuông nhỏ bằng nhau trên giấy và mười sáu mắt lưới của chúng trên băng. Mắt lưới to nhất, ở C, được tô màu.](figs/01-vi.svg)

Hôm qua, ô vuông nào trên giấy cũng có cùng một hệ số, nằm đâu cũng thế. Hôm nay mắt lưới ở C thì to, mắt lưới ở A thì nhỏ, và cái định thức duy nhất của Alice không dùng được nữa. "Thế thì lấy hệ số ở chính giữa," Oliver đề nghị, "chỗ hơn bù chỗ kém." Nhưng hệ số ở chính giữa là bao nhiêu, khi mắt lưới nào cũng méo?

## Gần như một cái hộp nghiêng

Alice chọn một chỗ và đứng yên ở đó, chỗ chính giữa có $u=\frac32$ và $v=\frac12$. Trên băng, đó là chỗ $(2;\ \frac32)$. Bây giờ chỉ cho $u$ tăng lên một chút. Ngay tại đây, $x$ và $y$ thay đổi nhanh chậm ra sao? Câu hỏi này đã có đạo hàm riêng trả lời. Ở Chương 4, muốn thấy đạo hàm riêng, người ta cắt quả núi: giữ yên một con số rồi đo độ dốc theo con số còn lại. Với $v$ cũng làm như thế.

| Tại chỗ $(u;\ v)$ | Khi chỉ $u$ tăng | Khi chỉ $v$ tăng |
|---|---:|---:|
| $x$ thay đổi với tốc độ | $2u$ | $-2v$ |
| $y$ thay đổi với tốc độ | $2v$ | $2u$ |

Ở chính giữa, bốn con số ấy là $3$, $-1$, $1$, $3$. Vậy một bước nhỏ dài $s$ theo hướng $u$ dời chỗ đứng trên băng đi khoảng $3s$ về phía đông và $s$ về phía bắc. Một bước nhỏ theo hướng $v$ dời chỗ đứng đi khoảng $s$ về phía tây và $3s$ về phía bắc. Hai mũi tên này là hai cạnh của một cái hộp nghiêng, và mắt lưới méo nằm gần như khít lên cái hộp ấy.

![Hình 2. Mắt lưới quanh chỗ (2; 3/2), sinh ra từ một ô vuông cạnh 1/2, và cái hộp nghiêng của hai mũi tên. Cạnh mắt lưới cong, cạnh hộp thẳng.](figs/02-vi.svg)

Hộp nghiêng là bài của hôm qua. Diện tích của hộp bằng $s^2$ nhân với độ lớn định thức của bảng. Bảng bốn độ dốc này chính là **ma trận Jacobi** của Chương 4, còn định thức của bảng gọi là **định thức Jacobi**:

$$\det\begin{pmatrix}2u&-2v\\2v&2u\end{pmatrix}=4u^2+4v^2$$

Con số này phải hỏi lại ở từng chỗ. Ở chính giữa, nó là $9+1=10$. Ở A là $4$, ở B là $16$, ở C là $20$ và ở D là $8$. Mỗi chỗ có hệ số riêng, và cùng một mẩu giấy thì ở C được nhiều băng gấp năm lần ở A.

![Hình 3. Hệ số ở chính giữa mỗi ô vuông nhỏ, ghi trên giấy. Ô càng đậm thì ứng với càng nhiều băng.](figs/03-vi.svg)

## Những chỗ sai đi đâu mất

Giờ có thể thử lời đề nghị của Oliver. Hệ số ở chính giữa là $10$, ô giấy có diện tích $1$, vậy khoảnh băng phải có diện tích $10$ mét vuông. Alice làm tiếp. Cô chia tờ giấy thành $4$ ô, rồi thành $16$ ô, lấy hệ số ở chính giữa mỗi ô, nhân với diện tích ô ấy, rồi cộng lại.

![Hình 4. Một hộp, bốn hộp, mười sáu hộp trên cùng một khoảnh băng cong. Những kẽ hở và những chỗ chồng lên nhau mỏng dần.](figs/04-vi.svg)

| Số ô nhỏ | Tổng các hộp | Diện tích đúng | Còn thiếu |
|---:|---:|---:|---:|
| 1 | 10 | 10,667 | 0,667 |
| 4 | 10,5 | 10,667 | 0,167 |
| 16 | 10,625 | 10,667 | 0,042 |
| 100 | 10,66 | 10,667 | 0,007 |

Diện tích đúng lấy ở đâu ra? Tìm diện tích ấy không cần tới lưới, chỉ cần lưỡi dao của Chương 10: cắt khoảnh băng cong thành những dải mảnh chạy từ tây sang đông. Ở phía đông, dải nằm ở độ cao $y$ dừng tại $4-\frac{y^2}{16}$, trên cạnh $u=2$. Ở phía tây, dải bắt đầu từ $1-\frac{y^2}4$ nếu nằm dưới D, và từ $\frac{y^2}4-1$ nếu nằm trên D. Vậy các dải dài $3+\frac{3y^2}{16}$ và $5-\frac{5y^2}{16}$, và

$$\int_0^2\Bigl(3+\frac{3y^2}{16}\Bigr)dy+\int_2^4\Bigl(5-\frac{5y^2}{16}\Bigr)dy=\frac{13}2+\frac{25}6$$

tức là $\frac{32}3$, khoảng $10{,}667$.

Nhưng vì sao phần thiếu lại mất dần? Nói rằng chỗ sai nào cũng nhỏ thì chưa đủ, vì số chỗ sai mỗi lúc một nhiều. Phải đem chỗ sai so với mắt lưới. Hãy nối bốn góc của một mắt lưới bằng những đoạn thẳng. Hình bốn cạnh ấy có diện tích đúng bằng cái hộp nghiêng. Mắt lưới chỉ khác hình ấy ở bốn mảnh lưỡi liềm mỏng, mỗi cạnh cong một mảnh. Lưỡi liềm ở cạnh mang số $u$ có diện tích $\frac13us^3$. Ở cạnh ngoài, nó được cộng thêm. Ở cạnh trong, nơi $u$ nhỏ hơn đúng $s$, nó bị trừ đi. Còn lại $\frac13s^4$. Hai cạnh mang số $v$ cũng để lại chừng ấy. Vậy mắt lưới lớn hơn cái hộp của nó đúng $\frac23s^4$. Ô vuông nằm ở đâu thì con số ấy cũng vậy. Có $\frac1{s^2}$ ô, nên tất cả các chỗ sai cộng lại là

$$\frac1{s^2}\cdot\frac23s^4=\frac23s^2$$

Với $s=\frac12$, con số này là $\frac23\cdot\frac14\approx0{,}167$, đúng như trong bảng. Khi cạnh ô giảm một nửa, số chỗ sai tăng gấp bốn, nhưng mỗi chỗ sai nhỏ đi mười sáu lần. Vì thế mà tổng các chỗ sai dần về $0$.

Với những tấm lưới khác, chỗ sai không có công thức gọn như vậy. Nhưng nếu bốn độ dốc của lưới thay đổi mà không nhảy vọt, thì ở gần mỗi chỗ, tấm lưới trông giống cái hộp nghiêng của mình, và chỗ sai chỉ chiếm một phần nhỏ của mắt lưới. Cái phần nhỏ ấy giảm về $0$ cùng lúc ở mọi mắt lưới. Mắt lưới nào cũng chỉ sai một phần nhỏ của mình, nên cả khoảnh băng cũng chỉ sai một phần nhỏ. Chứng minh cẩn thận nằm trong cuốn cẩm nang đi kèm tập này, mục 11.2, còn ở đây ta tạm tin điều đó.

Cái còn lại là một tích phân. Lấy mọi hệ số, nhân mỗi hệ số với mẩu giấy nhỏ của nó rồi cộng lại, ta được diện tích trên băng. Nếu trên băng có thứ gì đó, chẳng hạn tuyết, thì nhân thêm với độ dày ở đúng chỗ mà mẩu giấy ấy rơi xuống. Trên khoảnh băng cong, tuyết dày $\frac y{10}$ mét, nghĩa là ở mép phía nam không có tuyết, còn ở C dày $40$ xentimét. Với $y=2uv$, Alice được

$$\int_0^1\!\int_1^2\frac{2uv}{10}\cdot(4u^2+4v^2)\,du\,dv=1{,}8$$

tức là $1{,}8$ mét khối tuyết. Trước hết cô nhân ra, được $\frac45$ của $u^3v+uv^3$. Tích phân của $u^3v$ là $\frac{15}4\cdot\frac12$, của $uv^3$ là $\frac32\cdot\frac14$, cộng lại được $\frac94$, và $\frac45$ của số này là $1{,}8$. Bốn cạnh cong chẳng làm khó cô, vì trên giấy mọi cận đều thẳng. Đó là **định lý đổi biến**, cũng là quy tắc trong cuốn sổ: chuyển sang tờ giấy, lấy độ dày ở đúng chỗ của nó, rồi nhân với độ lớn của định thức Jacobi tại đó.

## Tờ hóa đơn

Giờ trở lại với cái ao. Oliver đã dùng một tấm lưới gồm vòng tròn và tia. Lưới ấy gọi tên một chỗ bằng khoảng cách $r$ tới giữa ao và góc quay $t$ đã đi được. Góc quay được đo bằng quãng đường trên vòng tròn bán kính $1$, nên trọn một vòng là $2\pi$.

![Hình 5. Một mắt lưới của lưới vòng. Ở khoảng cách r, góc quay t ứng với quãng đường dài r nhân t. Trong hình, r là 8 mét, bước ra ngoài dài 1 mét, góc quay là 1/4.](figs/05-vi.svg)

Mắt lưới ở đây gần như một cái hộp có hai cạnh vuông góc. Một cạnh là bước đi ra ngoài. Cạnh kia là quãng đường dọc theo vòng tròn, dài bằng $r$ nhân với góc quay, vì vòng tròn bán kính $r$ dài gấp $r$ lần vòng tròn bán kính $1$. Vậy hệ số ở đây là $r$. Đi trọn một vòng ao ta được

$$\int_0^{2\pi}\!\!\int_0^{10}r\,dr\,dt=2\pi\cdot50\approx314$$

đúng như phải thế. Nhưng Oliver đã cầm chổi đi hai vòng. Cậu lại thật thà, làm sao ghi vậy: $t$ đi từ $0$ đến $4\pi$. Thành ra $4\pi\cdot50\approx628$.

"Vòng thứ hai chẳng có hạt tuyết nào," cậu thú nhận. "Cháu cứ tưởng tại mình quét giỏi lên."

::: {.verse}
**Hai vòng quanh ao**

| Vòng đầu chổi quét quanh ao,
| Tuyết bay sạch bóng, băng nào cũng trong.
| Vòng hai chổi lướt thong dong,
| Sạch rồi, cậu vẫn một lòng quét thêm.
|
| Quét xong tính sổ bên thềm,
| Một ao mà sổ ghi kèm thành hai.
| Ao nằm dưới nắng ban mai,
| Vẫn tròn một cái, có hai bao giờ.
:::

![Hình 6. Trên giấy, vòng thứ hai là một hình chữ nhật nữa. Trên băng, vòng ấy rơi đúng xuống cái ao cũ.](figs/06-vi.svg)

Trên giấy, hai vòng nằm cạnh nhau. Trên băng, chúng nằm chồng lên nhau. Tổng lấy trên giấy đếm một chỗ đúng bằng số lần tấm lưới đi qua chỗ đó. Và định thức chẳng hề báo trước: nó bằng $r$, ở đâu ngoài điểm giữa ao cũng lớn hơn $0$, vòng đầu hay vòng sau đều thế. Định thức khác $0$ chỉ bảo đảm rằng ở gần chỗ ấy, tấm lưới không gập lại. Còn đi một quãng xa rồi có vòng về chỗ cũ hay không thì định thức không nói gì. Vậy quy tắc còn thiếu một từ, và từ ấy có trong sổ, nằm dưới một vết cà phê: *một lần*. Mỗi chỗ bên trong khoảnh băng phải ứng với đúng một cặp số.

Chỉ bên trong thôi ư? Nếu xét nét thì đi một vòng cũng đã phạm lỗi. Góc quay $0$ và góc quay $2\pi$ cho cùng một tia, nên mỗi chỗ trên tia ấy bị gặp hai lần. Còn ở khoảng cách $0$, mọi góc quay đều rơi vào một điểm giữa ao, nơi hệ số bằng $0$.

![Hình 7. Những nơi lưới một vòng gặp một chỗ nhiều lần: hai cạnh của tờ giấy rơi vào cùng một tia, cạnh thứ ba rơi vào điểm giữa.](figs/07-vi.svg)

Nhưng tất cả những chỗ ấy đều từ mép tờ giấy mà ra, mà mép thì chẳng nặng gì. Cứ cắt bỏ một dải dọc theo mép, hẹp bao nhiêu tùy ý. Ở phần còn lại, mỗi chỗ chỉ bị gặp một lần và quy tắc đúng, còn dải bị cắt có diện tích bé tùy ý, trên giấy cũng như trên băng. Vậy dọc theo mép, tấm lưới được phép gặp lại chỗ cũ. May cho cái ao tròn là thế, vì lưới vòng nào cũng phải khép lại ở một tia.

Cuối trang sổ còn một dòng chữ nhỏ: lấy độ lớn của định thức, không lấy dấu. Nếu $u$ và $v$ đổi tên cho nhau thì vẫn là tấm lưới ấy, nhìn từ mặt sau, và định thức mang thêm dấu trừ. Diện tích băng đâu vì thế mà thành số âm. Oliver gạch số $628$ đi và viết $314$.

## Con đường đã đi

![Hình 8. Quy tắc được tìm ra thế nào, và hai chỗ phải canh chừng.](figs/08-vi.svg)

Người đo băng trả tiền. Rồi bác đặt tờ hóa đơn cạnh hình vẽ những vòng tròn và ngắm cả hai hồi lâu. Hộp vuông thì chìa góc ra khỏi mép sông băng của bác. Tấm lưới trên vách đá đem xuống đây cũng không vừa. Còn tấm lưới vòng này chẳng chìa ra góc nào. Ngoài cái ao ra, lưới vòng còn đo được những gì nữa?

## Bí mật toán học

> **Định lý đổi biến.** Cho $D$ là một miền bị chặn của mặt phẳng, kể cả biên, và $\Phi$ là một ánh xạ từ $D$ vào mặt phẳng, có các đạo hàm riêng liên tục, kể cả ở biên. Giả sử ở bên trong $D$, ánh xạ $\Phi$ không gặp chỗ nào hai lần (tức là đơn ánh) và có định thức Jacobi khác $0$. Giả sử biên của $D$ có diện tích bằng $0$. Khi đó với mọi hàm $f$ liên tục trên $\Phi(D)$
>
> $$\begin{gathered}\iint_{\Phi(D)}f(x;\ y)\,dx\,dy\\=\iint_Df(\Phi(u;\ v))\,\lvert\det J_\Phi(u;\ v)\rvert\,du\,dv\end{gathered}$$
>
> trong đó, với $\Phi(u;\ v)=(x;\ y)$,
>
> $$\det J_\Phi=\det\begin{pmatrix}\dfrac{\partial x}{\partial u}&\dfrac{\partial x}{\partial v}\\[2ex]\dfrac{\partial y}{\partial u}&\dfrac{\partial y}{\partial v}\end{pmatrix}$$
>
> Với $f=1$, ta được diện tích của $\Phi(D)$. Trong $\mathbb R^n$ cũng đúng như vậy.

Cách đọc các ký hiệu: $\Phi$, đọc là phi, là tấm lưới. Nó đưa điểm $(u;\ v)$ trên giấy đến chỗ $(x;\ y)$ trên băng. Ở đây $D$ là tờ giấy kể cả mép, còn $\Phi(D)$ là khoảnh băng. Ký hiệu $\frac{\partial x}{\partial u}$ là đạo hàm riêng: $x$ thay đổi nhanh chậm thế nào khi chỉ có $u$ tăng. Ở vế trái ta đi trên băng, ở vế phải ta đi trên giấy. Nhiều sách viết định thức Jacobi là $\dfrac{\partial(x,y)}{\partial(u,v)}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hệ số tại một chỗ | Mắt lưới to ở C, mắt lưới nhỏ ở A | Biết một mẩu giấy ứng với bao nhiêu băng |
| Định thức Jacobi | Cái hộp nghiêng dưới mắt lưới méo | Tính hệ số từ bốn độ dốc |
| Tổng các chỗ sai | Nhiều gấp bốn, nhỏ đi mười sáu lần | Thấy vì sao dùng hộp là đủ |
| Một lần | Vòng thứ hai của Oliver | Không đếm một chỗ hai lần |
| Mép | Tia khép vòng và điểm giữa ao | Cho phép dùng những lưới khép kín |
| Độ lớn của định thức | Tấm lưới nhìn từ mặt sau | Giữ cho diện tích không thành số âm |

## Thử nghĩ xem

1. Trên một đường thẳng, lấy quy tắc $x=u^2$ với $u$ từ $-1$ đến $1$. Hệ số là độ lớn của độ dốc, $\lvert2u\rvert$. Tổng trên giấy là bao nhiêu, đoạn băng dài bao nhiêu, và sai ở đâu?
2. Với lưới $x=u^2-v^2$, $y=2uv$, hệ số $4u^2+4v^2$ bằng bao nhiêu tại $u=v=0$? Những điểm nào trên giấy rơi vào cùng một chỗ trên băng? Vì sao ở khoảnh băng của chúng ta chuyện ấy không gây hại?
3. Oliver quét ao đúng một lần, nhưng chỉ quét phần cách giữa ao hơn $5$ mét. Hóa đơn đúng phải ghi bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tổng là $\int_{-1}^1\lvert2u\rvert\,du=2$, nhưng $x$ chỉ đi từ $0$ đến $1$, nên đoạn băng dài $1$. Mỗi chỗ nằm giữa $0$ và $1$ bị gặp hai lần, một lần bởi $u$ và một lần bởi $-u$. 2. Ở đó hệ số bằng $0$. Hai điểm $(u;\ v)$ và $(-u;\ -v)$ rơi vào cùng một chỗ, chẳng hạn $(1;\ 0)$ và $(-1;\ 0)$ cùng rơi vào $(1;\ 0)$. Ngoài ra không còn cặp nào khác: bạn có thể kiểm tra rằng $u^2+v^2=\sqrt{x^2+y^2}$, nên biết chỗ trên băng là biết $u^2$ và $v^2$, chỉ còn chưa biết dấu. Mà $uv=\frac y2$ cũng đã biết, nên hoặc cả hai cùng đổi dấu, hoặc không số nào đổi. Khoảnh băng của chúng ta chỉ có $u$ từ $1$ đến $2$, nên trong mỗi cặp như thế nó chứa nhiều nhất một điểm. 3. Khoảng cách đi từ $5$ đến $10$, nên tích phân là $2\pi\cdot\frac{100-25}2=75\pi$, khoảng $236$ mét vuông. Cũng có thể lấy ao lớn bớt đi ao nhỏ: $100\pi-25\pi$.
:::

## Ghi chú lịch sử

**Một cái tên cho gọn.** Năm 1841, Carl Jacobi công bố một bài dài về những định thức này và gọi chúng là định thức hàm. Ông không phải người đầu tiên gặp chúng: một định thức như thế đã có trong một bài của Cauchy năm 1815. Năm 1852, James Joseph Sylvester dùng chữ "Jacobian", và năm sau ông giải thích rằng Jacobi gọi đó là định thức vi phân, còn ông gọi là "Jacobian" cho gọn. Ngày nay, trong sách tiếng Anh, chữ ấy có khi chỉ định thức, có khi chỉ cả bảng các độ dốc. Tiếng Việt phân biệt rõ hơn: ma trận Jacobi và định thức Jacobi.

*Nguồn: MacTutor, "Carl Gustav Jacob Jacobi"; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (J)", MacTutor.*

**Người lữ khách bị cướp dọc đường.** Năm 1822, Mikhail Ostrogradski sang Paris học toán. Ông vốn ít tiền, dọc đường lại bị cướp. Nhà sử học Victor Katz cho biết ông là người đầu tiên phát biểu định lý đổi biến cho số chiều bất kỳ, và cũng là người đầu tiên chứng minh định lý này cho tích phân kép bằng những mẩu vô cùng bé. Về sau, những nhà toán học khác tìm lại các kết quả ấy mà không nhắc đến tên ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Mikhail Vasilevich Ostrogradski", MacTutor.*
