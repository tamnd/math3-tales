---
title: Tháo rời một tiếng ồn
form: 2
quote: "Tôi là một tiếng ồn. Xưa nay tôi vẫn là một tiếng ồn. Mấy thứ trên bàn kia, làm ơn để lại chỗ cũ cho tôi."
by: "Tiếng ồn trong ống, nói với bác thợ làm thước"
---

Cạch, cạch, cạch, *cạch*. Nghỉ một chút, rồi lại cạch, cạch, cạch, *cạch*. Oliver ngồi dưới đường ống với cây bút chì, ghi lại từng tiếng mạnh bao nhiêu: $1$, $2$, $3$, $4$. Trên bàn đo này cái gì cũng được cho vào hộp, nên tiếng ồn cũng có một chiếc hộp bốn mặt số: $x=(1,2,3,4)$.

"Cháu mới chép nó ra thôi," bác thợ làm thước nói. "Bác muốn biết nó làm bằng gì cơ."

Mũi tên nào cũng do các thanh đo ghép thành. Nhưng nếu dùng các thanh $(1,0,0,0)$, $(0,1,0,0)$ và tiếp theo như thế thì ta chỉ biết thêm đúng những gì Oliver đã ghi: tiếng thứ nhất mạnh $1$, tiếng thứ hai mạnh $2$. Có điều chẳng ai bắt ta phải dùng những thanh ấy. Bốn thanh nào đôi một vuông góc cũng được, và để đo một thứ cứ lặp đi lặp lại, Alice muốn có những thanh đo cũng biết lặp đi lặp lại.

## Bốn thanh đo biết quay

Cô cho một chiếc kim quay. Trước tiếng gõ đầu tiên, kim chỉ số $1$, rồi sau mỗi tiếng nó quay thêm một góc không đổi. Muốn cho kim về lại số $1$ khi tiếng ồn bắt đầu lặp lại, bốn lần quay phải gộp thành một số nguyên vòng. Thế thì chỉ có bốn tốc độ: mỗi tiếng quay $0$, $1$, $2$ hoặc $3$ góc vuông. Cô ghi lại kim đứng ở đâu trong bốn tiếng gõ.

| Số góc vuông quay sau mỗi tiếng | Mũi tên |
|---|---|
| $0$ | $w_0=(1,\ 1,\ 1,\ 1)$ |
| $1$ | $w_1=(1,\ i,\ -1,\ -i)$ |
| $2$ | $w_2=(1,\ -1,\ 1,\ -1)$ |
| $3$ | $w_3=(1,\ -i,\ -1,\ i)$ |

![Hình 1. Bốn mũi tên biết quay. Trong mỗi chiếc hộp, kim đi từ mặt số này sang mặt số kia thì quay thêm một góc không đổi.](figs/01-vi.svg)

Chúng có vuông góc với nhau không? Cây thước soi gương các số bên trái rồi nhân. Nếu kim bên trái mỗi tiếng quay $j$ góc vuông, kim bên phải quay $k$, thì sau khi nhân còn lại $k-j$ góc vuông cho mỗi tiếng. Đặt $q=i^{\,k-j}$, thước chỉ $1+q+q^2+q^3$. Gọi tổng này là $S$ rồi nhân nó với $q$: số nào cũng dịch đi một chỗ, còn số cuối cùng thành $q^4=1$, tức là quay về đứng đầu. Vậy $qS=S$. Nếu $q$ khác $1$ thì $S$ chỉ có thể bằng $0$.

Trên hình vẽ, ta nối bốn kim lại, đầu kim này là gốc kim kia. Bước nào cũng dài như nhau, sau mỗi bước lại rẽ cùng một góc, góc ấy khác $0$ và khác một vòng trọn. Nếu cả thảy rẽ đủ một số nguyên vòng thì ta về đúng chỗ xuất phát. Bao nhiêu tiếng gõ cũng vậy.

![Hình 2. Bước đều, rẽ đều thì về chỗ cũ: bốn tiếng, mỗi tiếng rẽ một phần tư vòng; tám tiếng, mỗi tiếng rẽ một phần tám vòng hoặc ba phần tám vòng.](figs/02-vi.svg)

Nếu $j=k$ thì $q=1$ và thước chỉ $4$. Vậy mỗi mũi tên trong bốn mũi tên ấy dài $2$, và một nửa của nó, $f_k=\frac12w_k$, là một thanh đo.

## Trong tiếng ồn có gì

Giờ thì cây thước làm việc được rồi. Với thanh $f_1$, nó soi gương $(1,i,-1,-i)$ và chỉ

$$\langle f_1,x\rangle=\tfrac12\,(1-2i-3+4i)=-1+i.$$

Oliver tính ba thanh còn lại.

| Thanh đo | Phần $X_k=\langle f_k,x\rangle$ | Bình phương độ lớn |
|---|---|---|
| $f_0$ | $5$ | $25$ |
| $f_1$ | $-1+i$ | $2$ |
| $f_2$ | $-1$ | $1$ |
| $f_3$ | $-1-i$ | $2$ |

Cột cuối cộng lại được $30$. Còn chính các tiếng gõ thì sao? $1+4+9+16=30$. Oliver tưởng mình gặp may với mấy con số này. Nhưng các thanh đo vuông góc với nhau, mà khi ấy, như trong câu chuyện 8.2, bình phương độ dài lúc nào cũng bằng tổng bình phương các phần. Cỗ máy biến $(x_0,x_1,x_2,x_3)$ thành $(X_0,X_1,X_2,X_3)$ là máy unita, và máy bạn của nó, như trong câu chuyện 8.4, lắp tiếng ồn lại như cũ:

$$x=X_0f_0+X_1f_1+X_2f_2+X_3f_3.$$

Phép đổi thanh đo này được gọi là **biến đổi Fourier rời rạc**. Hãy nhìn $X_1=-1+i$ và $X_3=-1-i$: hai số này là ảnh trong gương của nhau. Khi các tiếng gõ là số thực thì lúc nào cũng thế. Thanh $f_3$ là ảnh trong gương của $f_1$ vì kim của nó quay theo chiều ngược lại, còn số thực thì là ảnh của chính nó. Vậy mỗi tích trong tổng của $X_3$ là ảnh trong gương của tích tương ứng trong tổng của $X_1$. Nhờ thế, trong $X_1f_1+X_3f_3$ các phần có $i$ triệt tiêu nhau.

![Hình 3. Tiếng ồn và các phần của nó. Hai thanh quay 1 góc vuông và 3 góc vuông đi thành đôi, tổng của chúng là số thực.](figs/03-vi.svg)

::: {.verse}
**Tháo tiếng ồn**

| Tiếng ồn có bốn phần cơ,
| Phần to nhất đứng trơ trơ bên này.
| Một phần đổi dấu luôn tay,
| Hai phần ngược hướng cùng quay mấy vòng.
|
| Cộng vào xem có hụt không:
| Vẫn nguyên bốn tiếng ở trong ống dài.
| Ba mươi tính lại chẳng sai,
| Tháo tung ra đó, chẳng ai phải đền.
:::

## Bỏ bớt một phần

Làm thế để được gì? Ta có thể bỏ bớt một phần. Thanh $f_2$ cứ mỗi tiếng lại đổi dấu, chính nó làm cho tiếng ồn nghe lạch cạch. Alice bỏ phần $-1$ của nó đi rồi lắp những phần còn lại. Kết quả là

$$(1{,}5;\ 1{,}5;\ 3{,}5;\ 3{,}5).$$

Hai tiếng nhẹ, hai tiếng mạnh. Bình phương khoảng cách đến tiếng ồn cũ là $4\cdot\frac14=1$, đúng bằng bình phương của phần bị bỏ. Ai muốn gửi một tiếng ồn đi mà có ít chỗ thì giữ những phần lớn, bỏ những phần nhỏ. Cứ nhìn các bình phương là biết trước tiết kiệm như thế sẽ mất bao nhiêu.

![Hình 4. Tiếng ồn, và tiếng ồn khi đã bỏ phần nhỏ nhất. Tiếng nào cũng xê dịch đúng một nửa.](figs/04-vi.svg)

Với những tiếng ồn thật, số lần đo nhiều hơn thế. Một giây nhạc có thể chứa hơn bốn mươi nghìn con số. Với $1024$ tiếng gõ, mỗi phần trong $1024$ phần cần $1024$ phép nhân, cả thảy là $1\,048\,576$. Nếu khéo xếp thứ tự công việc thì chỉ cần khoảng $1024\cdot10=10\,240$. Cách xếp ấy gọi là biến đổi Fourier nhanh. Vì sao chỉ cần ngần ấy phép nhân thì ở đây ta không chứng minh.

## Tiếng ù không có kẽ hở

Đường ống bên cạnh không kêu lạch cạch mà kêu ù ù, và trong tiếng ù thì không có từng tiếng gõ riêng. Độ mạnh của nó là một hàm số $g(t)$ lặp lại sau một vòng, từ $0$ đến $2\pi$. Với hàm số, cây thước lấy trung bình như trong câu chuyện 8.1: lấy liên hợp hàm thứ nhất, nhân với hàm thứ hai, rồi tính trung bình trên cả vòng.

Thanh đo biết quay thì ở đây cũng có. Gọi $e_k(t)=e^{ikt}$ là số có độ lớn $1$ mà kim đứng ở góc $kt$, tức là $\cos kt+i\sin kt$. Khi $t$ đi một vòng thì kim này quay $k$ vòng. Ở đây $k$ là số nguyên nào cũng được, kể cả số âm, khi kim quay theo chiều ngược lại.

Giữa $e_2$ và $e_5$ thì thước chỉ bao nhiêu? Chiếc gương làm cho kim bên trái quay ngược lại, nên nó đứng ở góc $-2t$. Nhân hai số thì cộng hai góc, mà $5t-2t=3t$. Vậy tích là một chiếc kim quay $3$ vòng. Quay trọn vòng thì kim chỉ về hướng nào cũng lâu như nhau, nên trung bình của nó bằng $0$. Cũng như thế, $e_j$ và $e_k$ cho một chiếc kim quay $k-j$ vòng. Chỉ khi $j=k$ thì kim này đứng yên ở số $1$, và trung bình là $1$. Vậy các $e_k$ là những thanh đo đôi một vuông góc, và bây giờ ta có vô số thanh.

## Chiếc răng cưa

Tiếng ù của đường ống này có hình răng cưa: giữa $0$ và $2\pi$ nó giảm đều, $g(t)=\frac{\pi-t}2$, rồi nhảy vọt lên lại. Trong đó có bao nhiêu phần của thanh $e_k$? Với $k=0$, thước chỉ trung bình của răng cưa, và số ấy bằng $0$. Với mọi $k$ khác, thước chỉ một tích phân:

$$c_k=\frac1{2\pi}\int_0^{2\pi}e^{-ikt}\,\frac{\pi-t}2\,dt=-\frac1{4\pi}\int_0^{2\pi}t\,e^{-ikt}\,dt.$$

Số hạng có $\pi$ biến mất, vì riêng chiếc kim $e^{-ikt}$ thì có trung bình bằng $0$. Giờ ta tích phân từng phần. Tích phân còn lại cũng là của một chiếc kim quay trọn vòng nên bằng $0$, thành ra chỉ phải tính giá trị ở hai đầu:

$$c_k=-\frac1{4\pi}\left[\frac ik\,t\,e^{-ikt}\right]_0^{2\pi}=-\frac1{4\pi}\cdot\frac{2\pi i}k=-\frac i{2k}.$$

Nếu bạn chưa học tích phân thì chỉ cần nhớ kết quả: $c_1=-\frac i2$, $c_2=-\frac i4$, và cứ thế. Giống như $f_1$ và $f_3$ lúc nãy, hai thanh ứng với $k$ và $-k$ đi thành đôi. Vì $e^{ikt}-e^{-ikt}=2i\sin kt$ nên hai phần của chúng gộp thành một sóng thực:

$$c_ke_k(t)+c_{-k}e_{-k}(t)=-\frac i{2k}\cdot2i\sin kt=\frac{\sin kt}k.$$

Vậy răng cưa làm bằng sóng:

$$\sin t+\frac{\sin2t}2+\frac{\sin3t}3+\dots$$

![Hình 5. Răng cưa trong hai vòng, và tổng của 1, 3 và 10 sóng đầu tiên. Răng cưa nhảy từ −1,57 lên 1,57. Đường nét đứt ở 1,71 cho thấy tổng của 10 sóng vọt lên cao đến đâu.](figs/05-vi.svg)

Mỗi tổng gồm hữu hạn sóng là một hình chiếu như trong câu chuyện 8.2. Dùng đúng những sóng ấy thì không tổng nào khác ở gần răng cưa hơn. Nhưng ngay sát chỗ nhảy, tổng nào cũng vọt cao hơn răng cưa. Trên hình, tổng của $10$ sóng có đỉnh ở $1{,}71$, mà răng cưa ở chỗ đó chỉ cao $1{,}43$. Thế là vọt quá $0{,}28$, khoảng chín phần trăm của cả bước nhảy. Với $40$ hay $80$ sóng, máy tính vẫn tìm ra $0{,}28$ ấy, chỉ có điều nằm sát chỗ nhảy hơn. Người ta chứng minh được rằng nó không bao giờ mất đi, nhưng ở đây ta không làm việc ấy.

Còn các bình phương? Từ $|c_k|^2=\frac1{4k^2}$, hai phần ứng với $k$ và $-k$ cộng lại được $\frac1{2k^2}$. Trung bình của $g(t)^2$ là $\frac{\pi^2}{12}$, khoảng $0{,}8225$. Với hữu hạn phần thì tổng luôn nằm bên dưới, vì hình chiếu không bao giờ dài hơn mũi tên của nó.

![Hình 6. Bình phương các phần của răng cưa, cộng đến k = 1, 2, 3 và tiếp nữa. Chúng nằm dưới đường nét đứt và mỗi lúc một gần đường ấy hơn.](figs/06-vi.svg)

Đến giới hạn thì các tổng chạm đúng đường ấy. Đó là đẳng thức Parseval cho vô số thanh đo. Muốn chứng minh, phải chỉ ra rằng các sóng lấy hết răng cưa, không để sót lại gì, và ở đây ta không làm việc ấy. Nhưng nếu dùng đẳng thức này thì chỉ cần nhân đôi các tổng là được một con số mà chẳng ai nghĩ sẽ đi tìm trong một đường ống kêu ù ù:

$$1+\frac14+\frac19+\frac1{16}+\dots=\frac{\pi^2}6.$$

## Con đường đã đi

![Hình 7. Từ bốn tiếng gõ đến vô số sóng.](figs/07-vi.svg)

Bác thợ làm thước nhấc phần $5$ ra khỏi hộp, áp vào tai và chẳng nghe thấy gì. Thiếu mấy phần biết quay, nó chỉ là một sức đẩy cứ đều đều không dứt. Bác đặt nó về chỗ cũ, và đường ống lại lạch cạch, nguyên vẹn như trước.

::: {.verse}
**Gửi bác thợ làm thước**

| Mũi tên dài bằng không,
| Ngăn tủ không đóng nổi.
| Bác soi gương bên trái,
| Thế là thước hết lỗi.
|
| Bác bào từng mũi tên
| Cho vuông góc mới thôi.
| Giờ tiếng ồn trên bàn
| Thành bốn con số rồi.
:::

Trước khi đi ngủ, Alice cho các tiếng gõ của $w_1$ dồn lên một chỗ, tiếng đầu xuống đứng cuối. Cô được $(i,-1,-i,1)$, mà đó chính là $i$ nhân với $w_1$. Với $w_2$ cô được $-1$ nhân với $w_2$. "Dồn lên một chỗ" là một cỗ máy, và cả bốn thanh đo đều là vector riêng của nó! Những cỗ máy nào có được một bộ thanh đo như thế, đôi một vuông góc?

## Bí mật toán học

> **Cơ sở Fourier.** Cho $N\ge1$ và $\omega=e^{2\pi i/N}$. Các vector
>
> $$f_k=\frac1{\sqrt N}\,(1,\omega^k,\omega^{2k},\dots,\omega^{(N-1)k}),\qquad k=0,\dots,N-1,$$
>
> tạo thành một cơ sở trực chuẩn của $\mathbb C^N$.
>
> **Biến đổi Fourier rời rạc.** Với $x=(x_0,\dots,x_{N-1})$, nó cho các tọa độ
>
> $$X_k=\langle f_k,x\rangle=\frac1{\sqrt N}\sum_{j=0}^{N-1}e^{-2\pi ijk/N}x_j.$$
>
> Phép biến đổi này là unita. Vì vậy $x=\sum_kX_kf_k$ và $\sum_k|X_k|^2=\sum_j|x_j|^2$.
>
> **Hàm số.** Với $\langle h,g\rangle=\frac1{2\pi}\int_0^{2\pi}\overline{h(t)}\,g(t)\,dt$, các hàm $e_k(t)=e^{ikt}$ với mọi số nguyên $k$ là trực chuẩn. Các số $c_k=\langle e_k,g\rangle$ được gọi là hệ số Fourier của $g$, và với mọi $n$ ta có
>
> $$\sum_{k=-n}^{n}|c_k|^2\le\lVert g\rVert^2.$$

$\omega$ là chữ cái Hy Lạp omega. Nó là số có độ lớn $1$ mà kim đứng ở một phần $N$ của một vòng. Với $N=4$, đó là $i$. Muốn chứng minh các vector này trực chuẩn, ta dùng tổng $S=qS$ trong câu chuyện, với $q=\omega^{k-j}$. Ký hiệu $\sum$ bảo ta cộng trên mọi số ghi bên dưới và bên trên nó, còn $\int$ chia cho $2\pi$ là trung bình trên một vòng. Dấu trừ ở số mũ là do chiếc gương ở bên trái. Nhiều chương trình máy tính bỏ hệ số $\frac1{\sqrt N}$ đi, rồi bù lại bằng hệ số $\frac1N$ ở phép biến đổi ngược.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cơ sở Fourier | Chiếc kim mỗi tiếng gõ lại quay thêm một góc không đổi | Thanh đo cho mọi thứ lặp đi lặp lại |
| $S=qS$ nên $S=0$ | Bước đều, rẽ đều thì vòng khép lại | Biết là vuông góc mà không cần tính |
| Biến đổi Fourier | Vẫn tiếng ồn ấy, thanh đo khác | Thấy nó làm bằng gì |
| $25+2+1+2=30$ | Bình phương các phần gộp thành bình phương độ dài | Biết bỏ một phần thì mất bao nhiêu |
| Tổng Fourier | Hình chiếu của răng cưa lên hữu hạn sóng | Dựng hàm số từ các sóng |

## Thử nghĩ xem

1. Bốn tiếng gõ mạnh như nhau, $x=(1,1,1,1)$: bốn phần của nó là gì?
2. Chỉ một tiếng gõ duy nhất, $x=(1,0,0,0)$: bây giờ bốn phần là gì?
3. Sáu tiếng gõ, sau mỗi tiếng kim quay một phần ba vòng. Tổng sáu vị trí của kim là bao nhiêu, và vì sao?

::: {.answers}
**Lời giải.** 1. $X=(2,0,0,0)$. Chỉ có thanh đo đứng yên góp mặt, và $|2|^2=4$ là tổng bình phương của các tiếng gõ. 2. $X=(\frac12,\frac12,\frac12,\frac12)$. Cả bốn thanh đo góp mặt như nhau, và $4\cdot\frac14=1$. 3. Tổng bằng $0$. Với $q=e^{2\pi i/3}$ ta có $q^6=1$ nên $qS=S$, mà $q\ne1$. Trên hình vẽ, ta đi hai lượt quanh một tam giác.
:::

## Ghi chú lịch sử

**Một bài viết không thuyết phục được ai.** Ngày 21 tháng 12 năm 1807, bản luận văn của Joseph Fourier về sự truyền nhiệt được đọc trước Institut, viện khoa học quốc gia ở Paris. Lagrange, Laplace, Monge và Lacroix được giao viết nhận xét. Năm 1808, Lagrange và Laplace phản đối đúng cái điều ngày nay mang tên ông, đó là khai triển hàm số thành chuỗi các sin và cosin, và những lời giải thích của ông không làm họ tin. Cuốn sách của ông về lý thuyết nhiệt ra mắt năm 1822.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Joseph Fourier", MacTutor History of Mathematics Archive.*

**Gauss nhanh hơn.** Biến đổi Fourier nhanh được nhiều người biết đến nhờ một bài báo của Cooley và Tukey năm 1965. Thế nhưng Carl Friedrich Gauss đã có một cách làm như vậy trong một bản thảo mà theo những gì còn suy ra được, ông viết vào tháng 10 và tháng 11 năm 1805. Ông thử nó với quỹ đạo của tiểu hành tinh Pallas, dùng mười hai con số, và nhận xét rằng cách này làm cho việc tính toán máy móc đỡ hẳn nhàm chán. Bản thảo ấy mãi đến năm 1866 mới được in, khi ông đã qua đời.

*Nguồn: M. T. Heideman, D. H. Johnson và C. S. Burrus, "Gauss and the History of the Fast Fourier Transform", IEEE ASSP Magazine, tháng 10 năm 1984.*
