---
title: Dưới tấm kính lúp mạnh
form: 2
quote: "Tôi đi trên đó cả đời rồi, có thấy chỗ nào cong đâu."
by: "Một con mọt, bàn về hình dạng của thế giới"
---

Trong thùng bột của bà thợ xay có một con mọt tin chắc rằng thế giới này thẳng. Mọt ta dài ba milimét, và hôm ấy đang bước dọc theo một vệt mực. Vệt mực là đường đi của nút bấc. Alice đã vẽ đường ấy lên tờ giấy to bằng cánh cửa bếp: thời gian sang phải, quãng đường lên trên, sau $t$ giây là $\frac{t^2}{10}$ mét. Cả bếp ai cũng thấy đường ấy cong. Riêng kẻ đang đi trên đó thì chẳng thấy gì.

Bên cạnh tờ giấy là bức thư của bác thợ đóng bánh xe. Sau mười giây, nút bấc đi qua chỗ sẽ đặt bánh xe, và đúng khoảnh khắc ấy có tốc độ $2$ mét mỗi giây. Đó là đạo hàm ở Chương 7.1, con số mà các tốc độ trung bình khép dần vào. Nhưng chỉ lát sau tốc độ đã khác. *Tôi tin được con số ấy trong bao lâu?*

## Một đường thẳng thay cho đường cong

Tin số $2$ nghĩa là coi như từ lúc này nút bấc giữ nguyên tốc độ. Vậy sau $h$ giây nữa, nút bấc ở mét thứ $10+2h$. Trên tờ giấy, đó là một đường thẳng, chính là tiếp tuyến. Còn chỗ thật thì là

$$\frac{(10+h)^2}{10}=10+2h+\frac{h^2}{10}.$$

Tiếp tuyến bỏ quên đúng một mẩu, $\frac{h^2}{10}$. Mẩu ấy có đáng lo không?

| $h$ (giây) | Nút bấc | Tiếp tuyến | Sai số | Sai số chia cho $h$ |
|---:|---:|---:|---:|---:|
| 1 | 12,1 | 12 | 0,1 | 0,1 |
| 0,5 | 11,025 | 11 | 0,025 | 0,05 |
| 0,1 | 10,201 | 10,2 | 0,001 | 0,01 |
| 0,01 | 10,02001 | 10,02 | 0,00001 | 0,001 |

![Hình 1. Đường đi của nút bấc, tiếp tuyến tại 10 và con mọt. Kính sẽ soi vào chấm tròn.](figs/01-vi.svg)

Bà thợ xay có một tấm kính lúp để soi xem trong bột có khách lạ hay không. Bà đưa kính lên điểm ứng với giây thứ mười. Qua kính chỉ thấy một mẩu ngắn của đường cong, nhưng mẩu ấy rộng bằng cả mặt kính. Rồi bà lấy tấm kính mạnh hơn, rồi tấm mạnh nhất trong nhà.

![Hình 2. Vẫn chỗ ấy, dưới ba tấm kính. Mặt kính cho thấy 5 giây về mỗi phía, rồi 1 giây, rồi một phần mười giây. Đường nét đứt là tiếp tuyến.](figs/02-vi.svg)

Dưới tấm kính cuối cùng, chẳng ai phân biệt được đường cong với tiếp tuyến, và mọi người công nhận rằng con mọt nói đúng, ít ra là đối với một con mọt. Cột cuối của bảng cho biết vì sao. Kính phóng to mọi thứ, sao cho khoảng thời gian ngắn $h$ choán hết mặt kính. Vậy phần sai số mà mắt nhìn thấy là sai số chia cho $h$, và số này cũng nhỏ dần.

Bây giờ thì nói rõ được rồi. Một hàm số có **xấp xỉ bằng đường thẳng** tại một chỗ, nói gọn là *thẳng khi nhìn gần*, nếu có một đường thẳng mà sai số đem chia cho $h$ vẫn tiến về $0$ cùng với $h$. Phần còn lại của câu chuyện sẽ chỉ ra rằng điều này cũng chính là có đạo hàm.

::: {.verse}
**Mọt kể chuyện nhà**

| Ông tôi xưa bước lối này,
| Đi hoài chẳng có một ngày rẽ ngang.
| Cha tôi theo lối thênh thang,
| Thẳng đường cụ bước, thẳng hàng cha theo.
| Người ta bảo lối cheo leo,
| Chắc ai to lắm mới trèo dốc cong.
:::

## Cây thước đúng hai lần

Oliver có một đường thẳng khác, theo cậu là tốt hơn. Cậu đặt thước qua hai dấu, dấu của giây thứ mười và dấu của giây thứ mười một. Đường này có độ dốc $2{,}1$. Thước đúng ở cả hai đầu, còn tiếp tuyến chỉ đúng ở một đầu. Cậu bảo: đúng hai lần thì phải hơn đúng một lần.

Quả thật, sau một giây thì cây thước của cậu thắng: sai số ở đó bằng $0$. Nhưng sau một phần mười giây, thước nói $10{,}21$, nút bấc ở $10{,}201$, và tiếp tuyến gần hơn gấp chín lần. Khi $h$ về $0$, cả hai sai số đều về $0$. Đường thẳng nào đi qua điểm ấy cũng được như thế. Vậy "sai số tiến về $0$" là một điều kiện quá rẻ. Cái đáng kể là sai số so với $h$.

| $h$ (giây) | Tiếp tuyến: sai số chia cho $h$ | Thước của Oliver: sai số chia cho $h$ |
|---:|---:|---:|
| 1 | 0,1 | 0 |
| 0,5 | 0,05 | 0,05 |
| 0,1 | 0,01 | 0,09 |
| 0,01 | 0,001 | 0,099 |

![Hình 3. Sai số so với bước đi. Với tiếp tuyến, số này teo dần. Với thước của Oliver, số này lớn dần tới một phần mười rồi ở lại đó.](figs/03-vi.svg)

Sai số của cây thước ngày càng gần một phần mười bước đi, mà một phần mười thì kính nào cũng không xóa được. Độ dốc khác cũng thế thôi. Lấy một đường có độ dốc $2$ và một đường có độ dốc $M$, cùng đi qua một điểm. Sau bước $h$, hai đường cách nhau $(M-2)\,h$. Chia cho $h$ thì được $M-2$, với mọi $h$, dưới mọi tấm kính. Nếu khe hở của đường này teo về $0$ thì khe hở của đường kia không thể. Vậy ở mỗi chỗ có nhiều nhất một đường thẳng như thế.

Đã đến lúc viết câu tổng quát. Gọi độ dốc là $L$, và gọi sai số, tức phần dư mà đường thẳng bỏ quên, là $r(h)$:

$$f(a+h)=f(a)+L\,h+r(h),\qquad\frac{r(h)}h\to0\quad\text{khi }h\to0.$$

Khi nào thì có một độ dốc $L$ như vậy? Chuyển $f(a)$ sang vế kia rồi chia cho $h$, vì $h$ khác $0$:

$$\frac{f(a+h)-f(a)}h=L+\frac{r(h)}h.$$

Bên trái là tốc độ trung bình, tức tỉ sai phân. Nếu mẩu cuối tiến về $0$ thì vế trái tiến về $L$, nên đạo hàm tồn tại và bằng $L$. Ngược lại, nếu đạo hàm tồn tại, ta lấy ngay số ấy làm $L$. Khi đó mẩu cuối là hiệu giữa tỉ sai phân và giới hạn của tỉ sai phân, nên phải tiến về $0$. Có cái này thì có cái kia, và ngược lại. Đạo hàm là độ dốc chịu được mọi tấm kính.

## Cạnh của cái rây

Bà thợ xay cần một cái rây hình vuông, diện tích $4{,}1$ đềximét vuông. Cạnh phải dài bao nhiêu? Diện tích $4$ thì cạnh là $2$, bà chỉ thuộc đến đó. Ta cần căn bậc hai ở gần $4$, mà tại đó đạo hàm của $\sqrt x$ là $\frac1{2\sqrt4}=\frac14$. Vậy diện tích thêm chút nào, cạnh dài thêm một phần tư chút ấy:

$$\sqrt{4{,}1}\approx2+\frac14\cdot0{,}1=2{,}025.$$

Cạnh thật là khoảng $2{,}02485$. Độ lệch chừng mười lăm phần nghìn milimét, chẳng lưỡi cưa nào biết đến một thứ như thế. Oliver mê quá, và từ đó tính căn nào cậu cũng dùng cách này.

| Diện tích | Tiếp tuyến tại 4 | Cạnh thật | Sai số |
|---:|---:|---:|---:|
| 4,1 | 2,025 | 2,0248 | 0,0002 |
| 4,4 | 2,1 | 2,0976 | 0,0024 |
| 5 | 2,25 | 2,2361 | 0,0139 |
| 9 | 3,25 | 3 | 0,25 |

![Hình 4. Căn bậc hai và tiếp tuyến tại 4. Gần 4 thì khó mà phân biệt, còn ở 9 thì tiếp tuyến cao hơn một phần tư.](figs/04-vi.svg)

Đến hàng cuối thì cậu có một cái rây cạnh $3{,}25$ cho một cái lỗ cạnh $3$. Tiếp tuyến chỉ hứa cho những bước nhỏ. Nhỏ đến đâu là tùy đường cong, và muốn biết thì phải nhìn vào sai số chứ nhìn đường thẳng không đủ. Đến Chương 9 ta sẽ biết sai số lớn nhất có thể là bao nhiêu.

Bác thợ cần đúng điều ấy. Mỗi cánh của bánh xe nằm trong nước chừng một phần ba giây. Trong thời gian đó, theo tiếp tuyến, nút bấc đi hai phần ba mét, còn sai số là $\frac1{10}\cdot\frac19$ mét, hơn một xentimét một chút. "Với một cánh thì bác cứ tin số $2$," Alice viết. "Đến cánh sau đã có nước mới, và nước ấy tới bánh xe lại có tốc độ $2$." Khi máng đã đầy nước thì đúng là như vậy: phần nước nào cũng vừa chảy qua đúng mười mét ấy.

## Chỗ mà kính nào cũng chịu

Có phải cứ nhìn thật gần thì cái gì cũng thẳng? Hãy gập đôi một tờ giấy, dựng lên như mái nhà, lật ngược lại rồi nhìn vào mép. Đó là đồ thị của $|x|$, khoảng cách từ $x$ đến $0$: bên phải đi lên với độ dốc $1$, bên trái đi xuống với độ dốc $-1$. Người ta đặt con mọt vào điểm ở $0$. Dưới tấm kính thứ nhất có một chỗ gãy. Dưới tấm mạnh nhất vẫn chỗ gãy ấy.

![Hình 5. Đồ thị của khoảng cách đến 0. Dưới tấm kính nào, chỗ gãy ở 0 trông cũng như nhau. Nhích khỏi 0 thì con mọt lại nói đúng.](figs/05-vi.svg)

Không thể khác được. Thu $h$ nhỏ đi mười lần thì $|h|$ cũng nhỏ đi mười lần, và tấm kính lại phóng cả hai lên như cũ. Ta thử độ dốc $L$ nào ở $0$ đi nữa, sai số chia cho $h$ vẫn là $1-L$ ở bên phải và $-1-L$ ở bên trái, mà hai số này không bao giờ cùng bằng $0$. Vậy tại $0$ không có đạo hàm. Ở mọi chỗ khác thì có, vì rời khỏi chỗ gãy là đường thẳng băng.

## Độ dốc không cần phép chia

Chia cho $h$ thì phiền, vì $h$ không được bằng $0$. Có một cách tránh phép chia. Hãy ghim một cái đinh vào điểm $a$ của đường cong, buộc vào đinh một sợi chỉ, rồi kéo chỉ đến một điểm $x$ bất kỳ khác. Gọi độ dốc của sợi chỉ là $q(x)$. Khi đó

$$f(x)-f(a)=q(x)\,(x-a),$$

và ở đây $x$ bằng $a$ cũng được, vì lúc ấy chỉ là $0=0$. Với nút bấc và $a=10$, độ dốc là $q(t)=1+\frac t{10}$, vì $\frac{t^2}{10}-10=\bigl(1+\frac t{10}\bigr)(t-10)$. Đúng tại $t=10$ thì không có sợi chỉ nào, nhưng công thức vẫn có giá trị ở đó, và giá trị ấy là $2$.

![Hình 6. Bên trái: các sợi chỉ từ cái đinh ở 10. Bên phải: độ dốc của chúng. Chấm ở 10 lấp chỗ hở, và độ cao của chấm là đạo hàm.](figs/06-vi.svg)

Khi $x\ne a$, độ dốc của sợi chỉ lại là tỉ sai phân. Nếu độ dốc ấy tiến tới một giới hạn, ta đặt giới hạn này vào chỗ $a$, và thế là $q$ liên tục tại đó, tức là không nhảy. Đây là cách thứ ba để nói cùng một điều: $f$ khả vi tại $a$ khi và chỉ khi có thể gán cho $q$ một giá trị tại $a$ để $q$ liên tục ở đó. Giá trị ấy là $f'(a)$. Ở 7.4 và 7.5, cách nói này sẽ giúp ta tránh hai tai nạn.

## Con đường đã đi

![Hình 7. Ba cách nói rằng một đường cong thẳng khi nhìn gần.](figs/07-vi.svg)

::: {.verse}
**Hai cây thước**

| Hai cây thước nằm đó,
| Cùng đi qua điểm này.
| Tấm kính soi xuống hỏi:
| Ai gần hơn, nói ngay?
|
| "Tôi," cây thứ nhất nói,
| "Lệch gần phần mười thôi."
| "Còn tôi," cây hai đáp,
| "Lệch vơi gần hết rồi."
|
| Kính mạnh thêm, mạnh nữa,
| Khe kia như lúc đầu.
| Khe này thì khép lại,
| Tìm mãi chẳng thấy đâu.
:::

Bác thợ hài lòng. Ba tuần sau, bác viết rằng bánh xe đã xong và đang trên xe bò chở tới. Bánh xe chạy được $2$ mét mỗi giây, bác đã quay thử bằng tay. Cuối trang có thêm một dòng: "Trước khi cho nước vào, xin bà cất hết đĩa trên kệ xuống." Bà thợ xay đọc hai lần rồi cứ để đĩa ở nguyên chỗ. Đĩa thì liên quan gì đến độ dốc?

## Bí mật toán học

> **Xấp xỉ tuyến tính.** Cho $f$ xác định trên một khoảng chứa $a$. Khi đó $f$ khả vi tại $a$ với $f'(a)=L$ khi và chỉ khi
> $$f(a+h)=f(a)+L\,h+r(h)\qquad\text{với}\qquad\lim_{h\to0}\frac{r(h)}h=0.$$
> Với mỗi $f$ và mỗi $a$ có nhiều nhất một số $L$ như vậy.
>
> **Tính gần đúng.** Với $h$ nhỏ, ta có $f(a+h)\approx f(a)+f'(a)\,h$. Chính xác đến đâu là tùy $r(h)$.
>
> **Dạng tích.** $f$ khả vi tại $a$ khi và chỉ khi có một hàm số $q$ liên tục tại $a$ sao cho $f(x)=f(a)+q(x)\,(x-a)$ với mọi $x$ trong khoảng. Khi đó $q(a)=f'(a)$.

Chữ $r$ là phần dư. Phần dư phải về $0$ nhanh hơn chính $h$. Vậy $r(h)=h^2$ thì được, còn $r(h)=\frac h{10}$ thì không. Trong dạng thứ nhất, $L\,h$ là một quy tắc biến bước đi nhỏ thành độ thay đổi nhỏ. Sau này, khi hàm số phụ thuộc vào nhiều số cùng lúc, ta không chia cho bước đi được nữa, nhưng một quy tắc như thế vẫn có.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thẳng khi nhìn gần | Con mọt dưới tấm kính mạnh nhất | Tính với đường thẳng thay cho đường cong |
| Sai số chia cho $h$ | Phần sai số nhìn thấy trong kính | Phân biệt tiếp tuyến với các đường khác |
| Chỉ có một đường | Cây thước đúng hai lần của Oliver | Mỗi chỗ có nhiều nhất một đạo hàm |
| Tính gần đúng | Cái rây $4{,}1$ | Tính nhanh ở gần một số đã biết |
| Chỗ gãy | Tờ giấy gập dưới mọi tấm kính | Một chỗ không có đạo hàm |
| $q(x)$ | Sợi chỉ buộc vào cái đinh | Tính độ dốc mà không chia cho số không |

## Thử nghĩ xem

1. Hãy nhẩm gần đúng $1{,}001^{10}$ và $\frac1{1{,}02}$. Mỗi trường hợp bạn dùng tiếp tuyến nào?
2. Hãy khai triển $(2+h)^3$. Phần nào là đường thẳng, phần nào là phần dư, và đạo hàm của $x^3$ tại $2$ là bao nhiêu?
3. Oliver tìm được một đường thẳng có sai số $r(h)=\sqrt{|h|}$. Cậu nói: "Sai số về $0$, vậy là có đạo hàm rồi." Tấm kính cho thấy điều gì?

::: {.answers}
**Lời giải.** 1. Tiếp tuyến của $x^{10}$ tại $1$ có độ dốc $10$ (điều này sẽ chứng minh ở 7.4), nên $1{,}001^{10}\approx1{,}01$. Giá trị thật là $1{,}0100451$. Tiếp tuyến của $\frac1x$ tại $1$ có độ dốc $-1$, nên $\frac1{1{,}02}\approx0{,}98$. Giá trị thật là $0{,}98039$. 2. $(2+h)^3=8+12h+6h^2+h^3$. Đường thẳng là $8+12h$, phần dư là $6h^2+h^3$. Phần dư chia cho $h$ là $6h+h^2$, tiến về $0$. Vậy đạo hàm là $12$. 3. $\frac{\sqrt{|h|}}{|h|}=\frac1{\sqrt{|h|}}$ lớn lên vô hạn khi $h$ nhỏ dần. Kính càng mạnh thì khe hở càng rộng chứ không hẹp lại. Đường thẳng ấy không phải tiếp tuyến.
:::

## Ghi chú lịch sử

**Cuộc cãi vã về tiếp tuyến.** Pierre de Fermat có một cách tìm tiếp tuyến, René Descartes cũng có một cách. Descartes cho rằng công trình của Fermat làm công trình của mình kém quan trọng đi, nên ông công kích. Nhiều nhà toán học khác bị lôi vào cuộc tranh cãi, và Desargues phải đứng ra làm trọng tài. Fermat được chứng tỏ là đúng. Khi ấy Descartes viết rằng cách làm sau cùng của Fermat rất tốt, và nếu ngay từ đầu được giải thích như thế thì ông đã chẳng phản đối chút nào. Dù vậy, ông vẫn bảo Mersenne rằng một tiếp tuyến của Fermat là sai, tuy tiếp tuyến ấy đúng. Đường cong trong câu chuyện, đường cycloid, tại điểm ấy chỉ có một tiếp tuyến, bất kể ai là người vẽ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pierre de Fermat", MacTutor.*

**Tam giác của Barrow.** Isaac Barrow dạy ở Cambridge khi Newton còn trẻ. Trong các bài giảng hình học, ông muốn tìm tiếp tuyến "mà không phải tính toán phiền phức hay mệt mỏi". Tiếp tuyến của ông là giới hạn của một dây cung có hai đầu tiến lại gần nhau, và tam giác nhỏ nằm dưới dây cung ấy ngày nay gọi là tam giác vi phân. Theo MacTutor, công trình này là điểm xuất phát cho phép tính vi tích phân của Newton. Tam giác nhỏ có một cạnh là bước đi, một cạnh là độ thay đổi, và độ dốc là thương của hai cạnh ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Isaac Barrow" và "The rise of calculus", MacTutor.*
