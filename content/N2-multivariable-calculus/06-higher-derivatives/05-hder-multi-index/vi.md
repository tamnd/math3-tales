---
title: Cái nhãn cho từng số hạng
form: 2
quote: "Tôi từng được xếp vào ba ngăn, dưới ba cái tên. Lần nào cũng chỉ là tôi."
by: "Một chiếc găng tay, mùa xuân mới tìm thấy"
---

Bác thợ mộc phải dùng bốn chuyến xe trượt mới chở hết cái tủ, và khi đến cửa nhà gỗ, bác hỏi được phép phá bức tường nào. Tủ có 1024 ngăn kéo, ngăn nào cũng có khung đồng nhỏ để cài nhãn. Người đặt đóng tủ là Oliver.

Cậu có lý do hẳn hoi. Bác canh tuyết muốn có những tấm ván tốt hơn. Tấm ván phẳng biết hai độ dốc của một chỗ. Tấm ván cong ở mục 6.4 còn biết mỗi độ dốc thay đổi thế nào theo từng hướng, tức là biết thêm bốn số, các đạo hàm cấp hai. Muốn tốt hơn nữa, tấm ván phải biết bốn số ấy thay đổi thế nào, rồi chính những thay đổi ấy lại đổi ra sao. Oliver đã đếm. Mỗi lần lấy đạo hàm lại phải chọn giữa đông và bắc, nên cứ thêm một cấp thì số lượng tăng gấp đôi: 2, 4, 8, đến đạo hàm cấp mười là $2^{10}=1024$. Mỗi số ấy cậu dành cho một ngăn. Còn các cấp thấp hơn để đâu thì cậu quên chưa tính.

"Thế cần tìm một số thì bác mở ngăn nào?" bác canh tuyết hỏi. Chuyện đó thì chưa ai nghĩ tới.

## Tám dãy chữ, bốn cái nhãn

Mọi người thử trước với đạo hàm cấp ba, vì chỉ cần tám ngăn. Trên mỗi nhãn, cô bé Alice viết một dãy chữ: Đ là lấy đạo hàm về phía đông, B là về phía bắc, theo đúng thứ tự lấy. ĐĐB nghĩa là về đông, lại về đông, rồi về bắc. Viết theo cách kia thì đó là $f_{xxy}$.

Mặt đất vẫn là sườn núi của bác canh tuyết, cao hơn nhà bác $x^3y+y^2$ mét, và chỗ đang xét là chân cột $(1;\ 2)$. Với dãy ĐĐB, ta lần lượt được $3x^2y$, $6xy$ và $6x$, tại chân cột là 6. Cứ thế Alice tính hết các dãy.

![Hình 1. Tám ngăn kéo cho đạo hàm cấp ba tại chân cột, và con số Alice cất vào từng ngăn.](figs/01-vi.svg)

Ba ngăn cùng đựng số 6. Chẳng phải tình cờ. Đổi chỗ hai chữ cuối thì ĐĐB thành ĐBĐ, đổi chỗ hai chữ đầu thì ĐBĐ thành BĐĐ. Theo định lý Schwarz ở mục 6.2, hai chữ đứng cạnh nhau đổi chỗ được cho nhau mà con số vẫn giữ nguyên, miễn là các đạo hàm không nhảy. Vậy mọi dãy có hai chữ Đ và một chữ B đều phải dẫn đến cùng một số 6.

Vậy chỉ cần biết mấy lần về đông, mấy lần về bắc. Nhãn chung của ba ngăn này là $(2;\ 1)$. Đạo hàm cấp ba có bốn nhãn: $(3;\ 0)$, $(2;\ 1)$, $(1;\ 2)$ và $(0;\ 3)$.

![Hình 2. Dãy nào rơi về nhãn nấy. Những dãy chỉ khác nhau ở thứ tự thì về chung một nhãn.](figs/02-vi.svg)

| Cấp của đạo hàm | Số dãy | Số nhãn |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 4 | 3 |
| 3 | 8 | 4 |
| 10 | 1024 | 11 |

Cấp $m$ có $m+1$ nhãn, vì số chữ Đ có thể là 0, 1, 2, ..., $m$, còn lại là chữ B. Vậy riêng đạo hàm cấp mười chỉ cần mười một ngăn. Tấm ván bậc mười còn cần cả độ cao và mọi cấp thấp hơn. Tất cả là $1+2+3+\cdots+11=66$ ngăn, thừa ra 958 ngăn. Mèo Euclid nhận một ngăn thừa ở hàng thứ hai.

## Mỗi ngăn góp bao nhiêu?

Bây giờ phải lấy các số trong ngăn mà làm ra tấm ván tốt hơn. Nếu đi về đông $h$ dây, về bắc $k$ dây, thì mỗi số góp bao nhiêu vào độ cao?

"Giống lần trước thôi," Oliver nói. "Độ cong được một phần hai. Thế thì đạo hàm cấp ba được một phần ba."

Giáo sư Abel khuyên hãy xem trước trường hợp chỉ đi về một hướng. Ở mục 6.4, đi được quãng $t$ thì độ cong $b$ cho độ dốc $bt$, và mức lên là diện tích dưới đường độ dốc, tức là $\frac{bt^2}{2}$. Lần này cho chính độ cong tăng từ 0, mỗi đơn vị đường đi tăng $c$. Khi ấy độ cong là $ct$. Độ dốc là diện tích dưới đường độ cong, bằng $\frac{ct^2}{2}$. Mức lên là diện tích dưới đường độ dốc, bằng $\frac{ct^3}{6}$, vì đạo hàm của $\frac{t^3}{6}$ là $\frac{t^2}{2}$. Thêm một bước nữa thì gặp $\frac{t^4}{24}$. Cứ mỗi bước lại chia thêm cho số nguyên kế tiếp, nên đạo hàm cấp $m$ được nhân với

$$\frac1{1\cdot2\cdot3\cdots m}=\frac1{m!}.$$

Vậy phải là một phần sáu, không phải một phần ba. Ký hiệu $m!$ đọc là "$m$ giai thừa", và người ta quy ước $0!$ bằng 1.

Bây giờ ta đi chéo, thẳng từ $(a;\ b)$ đến $(a+h;\ b+k)$, trong một đơn vị thời gian. Ở thời điểm $t$, độ cao là

$$g(t)=f(a+th;\ b+tk).$$

Độ cao ấy đổi nhanh hay chậm? Nó đổi một phần vì ta đi về đông, phần này nhân với $h$, và một phần vì ta đi về bắc, phần này nhân với $k$:

$$g'=h\,f_x+k\,f_y.$$

Dọc đường, chính $f_x$ và $f_y$ cũng đổi, và đổi theo đúng quy tắc ấy. Vậy mỗi số hạng lại tách thành hai. Vì $f_{xy}=f_{yx}$ nên trong bốn số hạng có hai số hạng gộp được với nhau:

$$\begin{aligned}g''&=h\,(h\,f_{xx}+k\,f_{xy})+k\,(h\,f_{yx}+k\,f_{yy})\\&=h^2f_{xx}+2hk\,f_{xy}+k^2f_{yy}.\end{aligned}$$

Đó chính là biểu thức trong ngoặc ở mục 6.4. Đến lần thứ ba thì có tám số hạng, mỗi dãy một số hạng, mỗi chữ Đ kèm một thừa số $h$, mỗi chữ B kèm một thừa số $k$. Dãy ĐĐB góp $h^2k\,f_{xxy}$, dãy ĐBĐ và dãy BĐĐ cũng góp đúng như vậy. Nhãn $(2;\ 1)$ xuất hiện ba lần, mà $g'''$ được nhân với $\frac1{3!}=\frac16$. Vậy ta nhân con số ở nhãn này với $\frac36=\frac12$.

## Ba tấm thẻ

Không viết hết các dãy ra, làm sao biết là ba? Alice lấy ba tấm thẻ Đ, Đ và B. Ba tấm thẻ xếp được theo $3!=6$ thứ tự. Nhưng hai thẻ Đ trông y như nhau. Hai thẻ ấy có đổi chỗ thì cũng chẳng ai biết, nên mỗi dãy bị đếm hai lần. Vậy có $6:2=3$ dãy.

![Hình 3. Sáu thứ tự của ba tấm thẻ mà chỉ có ba dãy. Ở đây hai thẻ Đ được tô màu để dễ phân biệt.](figs/03-vi.svg)

Với nhãn nào cũng làm được như vậy. Giả sử nhãn ghi $a$ lần về đông, $b$ lần về bắc, với $a+b=m$. Có $m!$ cách xếp $m$ tấm thẻ. Các thẻ Đ đổi chỗ cho nhau theo $a!$ cách, các thẻ B theo $b!$ cách, mà không ai nhận ra. Vì thế

$$\text{số dãy}=\frac{m!}{a!\,b!}.$$

Đem chia cho $m!$ thì $m!$ mất đi, chỉ còn $\frac1{a!\,b!}$, và đó chính là hệ số cần ghi thêm lên nhãn. Với $(3;\ 0)$, hệ số là $\frac16$, với $(2;\ 1)$ là $\frac12$. Với tấm ván cong thì được $\frac12$, $1$ và $\frac12$, đúng như ở mục 6.4, nơi số hạng hỗn hợp không có một phần hai.

![Hình 4. Các nhãn đến cấp 4 cùng hệ số. Mỗi đường chéo là một cấp, và cấp sau nhiều hơn cấp trước một nhãn.](figs/04-vi.svg)

## Một dòng cho mọi tấm ván

Cái nhãn như thế gọi là **đa chỉ số**. Người ta thường đặt tên cho nó bằng chữ cái Hy Lạp $\alpha$, đọc là "an-pha". Với $\alpha=(a;\ b)$, ta viết $|\alpha|=a+b$ cho cấp, $\alpha!=a!\,b!$ cho giai thừa, và $\partial^\alpha f$ cho đạo hàm lấy $a$ lần về đông, $b$ lần về bắc. Cả bước đi là $\mathbf h=(h;\ k)$, và $\mathbf h^\alpha$ nghĩa là $h^ak^b$. Với những ký hiệu ấy, **đa thức Taylor bậc $m$** nằm gọn trên một dòng. Oliver nhìn dòng ấy rồi nhìn bốn tờ giấy kín chữ của mình, lòng có chút ghen tị:

$$T_m=\sum_{|\alpha|\le m}\frac{\partial^\alpha f}{\alpha!}\,\mathbf h^\alpha.$$

Mọi đạo hàm đều tính tại chỗ đã chọn. Đọc thành lời: với mỗi nhãn đến cấp $m$, lấy số trong ngăn, chia cho giai thừa của nhãn, nhân với tích các bước, rồi cộng tất cả lại.

Ở mục 6.4, tấm ván cong tại chân cột báo mức lên $1{,}76$ cho bước $(0{,}1;\ 0{,}2)$, còn thiếu $0{,}0082$. Alice mở các ngăn cấp ba. Ngăn $(3;\ 0)$ đựng 12, góp $\frac{12}{6}\cdot0{,}1^3=0{,}002$. Ngăn $(2;\ 1)$ đựng 6, góp $\frac62\cdot0{,}1^2\cdot0{,}2=0{,}006$. Ở cấp 4 chỉ có một số khác 0, là số 6 trong ngăn $(3;\ 1)$, góp $\frac66\cdot0{,}1^3\cdot0{,}2=0{,}0002$. Cộng lại vừa đúng $0{,}0082$, không còn thiếu gì. Bản thân mặt đất $x^3y+y^2$ là một đa thức bậc 4, nên tấm ván bậc 4 chính là mặt đất.

Phần lớn hàm số không dừng lại như thế. Nhưng ở gần chỗ đã chọn, các tấm ván vẫn có thể ngày càng tốt hơn. Với $e^x\cos y$ tại $(0;\ 0)$, các đạo hàm cấp ba theo thứ tự nhãn là 1, 0, $-1$ và 0, nên tấm ván có thêm $\frac{x^3}{6}-\frac{xy^2}{2}$. Tại $(0{,}1;\ 0{,}2)$, giá trị của hàm số là khoảng $1{,}0831411$, còn các tấm ván báo:

| Bậc | Tấm ván | Sai khoảng |
|---:|---:|---:|
| 1 | 1,1 | 0,017 |
| 2 | 1,085 | 0,0019 |
| 3 | 1,0831667 | 0,000026 |
| 4 | 1,0831375 | 0,0000036 |

Lời hứa vẫn như ở mục 6.4, chỉ cao hơn mỗi lần một cấp. Nếu hàm số thuộc lớp $C^m$, nghĩa là các đạo hàm đến cấp $m$ không nhảy, thì sai số của tấm ván bậc $m$ nhỏ cả khi đem so với lũy thừa bậc $m$ của bước đi. Lý do cũng vẫn thế: tấm ván coi các đạo hàm cấp cuối như đứng yên suốt quãng đường, mà trên một quãng ngắn thì chúng hầu như không đổi.

## Thêm hướng lên trên

Không khí phía trên sườn núi có nhiệt độ, và nhiệt độ ấy phụ thuộc vào ba số: xa bao nhiêu về đông, xa bao nhiêu về bắc và cao bao nhiêu. Bây giờ các dãy viết bằng ba chữ cái, và đạo hàm cấp ba có $3^3=27$ dãy. Còn bao nhiêu nhãn?

Lấy ba hạt cườm, mỗi hạt là một lần lấy đạo hàm, và hai que nhỏ. Hạt đứng trước que thứ nhất tính cho hướng đông, hạt giữa hai que tính cho hướng bắc, hạt sau que thứ hai tính cho hướng lên. Mỗi cách xếp là một nhãn, mỗi nhãn là một cách xếp. Có năm chỗ, phải chọn hai chỗ để đặt que, tức là có $\frac{5\cdot4}{2}=10$ cách. Vậy 10 nhãn là đủ cho 27 dãy.

![Hình 5. Hạt và que. Mỗi cách xếp ba hạt với hai que là một nhãn cho ba hướng.](figs/05-vi.svg)

Trên nhãn bây giờ có ba số, nhưng dòng công thức của đa thức Taylor vẫn y nguyên từng chữ.

## Khi thêm ngăn cũng chẳng ích gì

Thế thì cứ đủ ngăn là sai số nhỏ bao nhiêu cũng được? Ở chỗ gần thì thường là vậy. Nhưng hãy xem $\frac1{1-x-y}$. Bước về đông và bước về bắc làm $x+y$ thay đổi như nhau, nên đây là hàm số $\frac1{1-s}$ với $s=x+y$. Các tấm ván lần lượt là $1$, rồi $1+s$, rồi $1+s+s^2$, và tiếp tục như thế.

| Bậc | Tại (0,1; 0,2) | Tại (1; 1) |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 1,3 | 3 |
| 2 | 1,39 | 7 |
| 3 | 1,417 | 15 |
| hàm số | 1,42857 | −1 |

Tại $(1;\ 1)$, tấm ván sau lại tệ hơn tấm ván trước. Ở đây $s=2$, mà mỗi tấm ván mới cộng thêm lũy thừa kế tiếp của $s$, tức là 2, 4, 8 và cứ thế. Muốn tổng ổn định dần thì các lũy thừa ấy phải nhỏ dần, vậy $s$ phải nằm giữa $-1$ và $1$. Tại $s=1$, mẫu số bằng 0 và hàm số chạy ra vô cực. Tại $s=-1$, hàm số chẳng có chuyện gì cả. Thế mà quá đường ấy, các tấm ván cũng hỏng: tại $(-1;\ -1)$, nơi $s=-2$, chúng báo $1$, $-1$, $3$, $-5$, còn hàm số là $\frac13$.

Lời hứa nói về một bậc cố định và những bước đi nhỏ dần. Nó không nói gì về một bước đi cố định và những bậc lớn dần.

![Hình 6. Các tấm ván bậc 1, 2 và 3 của 1/(1 − s), với s = x + y. Giữa hai đường đứt, chúng tiến lại gần hàm số. Ra ngoài thì chúng đi lạc, ở cả hai phía.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một cái tủ quá lớn đến một dòng cho mọi tấm ván.](figs/07-vi.svg)

Cái tủ được ở lại, vì chẳng ai muốn khiêng xuống núi lần nữa. Có 66 ngăn đựng đạo hàm. Những ngăn còn lại là chỗ ở của găng tay, thìa, dây buộc, một con mèo, và một tờ hóa đơn mà Oliver chưa cho ai xem. Mặt trong nắp tủ có mấy dòng Alice viết:

::: {.verse}
**Tủ nghìn ngăn**

| Cậu ghi từng lối bắc đông,
| Dãy nào ngăn nấy, chất chồng lên nhau.
| Tủ về đến cửa đã lâu,
| Nghìn ngăn, một số, biết đâu mà lần.
| Trước sau đổi chỗ xoay vần,
| Vẫn con số ấy, chỉ cần một ngăn.
| Ngăn thừa để cất găng khăn,
| Một ngăn hàng dưới, mèo lăn ra nằm.
:::

Lúc xếp các ngăn cấp hai cho $e^x\cos y$, Alice để ý thấy một chuyện. Ngăn $(2;\ 0)$ đựng số 1, ngăn $(0;\ 2)$ đựng số $-1$, cộng lại thành 0. Cô thử ở chỗ khác, rồi chỗ khác nữa. Lần nào hai số cũng khác lần trước, và lần nào chúng cũng bù nhau vừa hết. Mặt đất mà độ cong về đông và độ cong về bắc luôn bù nhau vừa hết thì trông ra sao?

## Bí mật toán học

> **Đa chỉ số** cho $n$ biến là một dãy $\alpha=(\alpha_1,\dots,\alpha_n)$ gồm các số nguyên không âm. Ta viết
>
> $$\begin{gathered}|\alpha|=\alpha_1+\cdots+\alpha_n,\qquad \alpha!=\alpha_1!\cdots\alpha_n!,\\\mathbf h^\alpha=h_1^{\alpha_1}\cdots h_n^{\alpha_n}.\end{gathered}$$
>
> $\partial^\alpha f$ là đạo hàm riêng của $f$ lấy $\alpha_1$ lần theo biến thứ nhất, $\alpha_2$ lần theo biến thứ hai, và cứ vậy đến biến cuối.
>
> **Đếm.** Có $\frac{m!}{\alpha!}$ dãy mang nhãn $\alpha$, nếu $|\alpha|=m$. Với hai biến có $m+1$ nhãn cấp $m$, với ba biến có $\frac{(m+1)(m+2)}{2}$ nhãn.
>
> **Công thức Taylor bậc $m$.** Cho $f$ thuộc lớp $C^m$ ở gần điểm $\mathbf a$. Khi ấy
>
> $$f(\mathbf a+\mathbf h)=\sum_{|\alpha|\le m}\frac{\partial^\alpha f(\mathbf a)}{\alpha!}\,\mathbf h^\alpha+R(\mathbf h),$$
>
> và $R(\mathbf h)$ chia cho lũy thừa bậc $m$ của độ dài $\mathbf h$ tiến về 0 khi $\mathbf h$ tiến về $\mathbf 0$.
>
> **Dạng chính xác của phần dư.** Nếu $f$ thuộc cả lớp $C^{m+1}$ trên trọn đoạn thẳng từ $\mathbf a$ đến $\mathbf a+\mathbf h$ thì trên đoạn ấy có một điểm $\mathbf c$ sao cho
>
> $$R(\mathbf h)=\sum_{|\alpha|=m+1}\frac{\partial^\alpha f(\mathbf c)}{\alpha!}\,\mathbf h^\alpha.$$

Cách đọc các ký hiệu: $\sum_{|\alpha|\le m}$ nghĩa là "cộng theo mọi nhãn có cấp nhiều nhất là $m$". $\mathbf a$ là chỗ đang xét, $\mathbf h=(h_1,\dots,h_n)$ là bước đi. $R(\mathbf h)$ là phần dư, tức là phần tấm ván còn thiếu. Lũy thừa với số mũ 0 bằng 1, và $0!=1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dãy và nhãn | ĐĐB, ĐBĐ và BĐĐ cùng đựng số 6 | Chỉ giữ $m+1$ số thay vì $2^m$ số |
| $\frac1{m!}$ | Độ cong, độ dốc, độ cao: mỗi thứ là diện tích dưới đường của thứ trước | Biết đạo hàm cấp cao góp bao nhiêu |
| $\frac{m!}{a!\,b!}$ | Ba tấm thẻ, hai tấm giống nhau | Đếm số dãy chung một nhãn |
| Đa chỉ số | Cái nhãn trên ngăn kéo | Viết mọi tấm ván trên một dòng |
| Hạt và que | Ba hạt, hai que, 10 cách xếp | Đếm nhãn khi có ba hướng |
| Thêm số hạng | 1, 3, 7, 15 thay cho −1 | Ở chỗ xa thì đừng tin bậc cao |

## Thử nghĩ xem

1. Đạo hàm cấp hai theo ba hướng có những nhãn nào, và hệ số của từng nhãn là bao nhiêu?
2. Trong tấm ván bậc 4, $f_{xxyy}\,h^2k^2$ được nhân với số nào?
3. Ở một chỗ khác của mặt đất $x^3y+y^2$, ngăn $(3;\ 0)$ đựng số 0. Chỗ ấy ở đâu?

::: {.answers}
**Lời giải.** 1. Có sáu nhãn: $(2;\ 0;\ 0)$, $(0;\ 2;\ 0)$ và $(0;\ 0;\ 2)$ với hệ số $\frac12$, rồi $(1;\ 1;\ 0)$, $(1;\ 0;\ 1)$ và $(0;\ 1;\ 1)$ với hệ số 1. 2. Giai thừa của $(2;\ 2)$ là $2!\cdot2!=4$, nên số ấy là $\frac14$. Có thể thử lại bằng cách đếm dãy: có $\frac{24}{4}=6$ dãy, và $\frac6{24}=\frac14$. 3. Số trong ngăn $(3;\ 0)$ là $6y$, nên bằng 0 khi $y=0$, tức là ở thẳng về đông hoặc thẳng về tây của nhà bác canh tuyết.
:::

## Ghi chú lịch sử

**Hai mươi nghìn cái nhãn.** Nhà toán học Pháp Laurent Schwartz (có chữ t) không phải ông Schwarz của định lý ở mục 6.2, người sống trước ông một thế kỷ. Ông nổi tiếng nhờ lý thuyết phân bố, công bố lần đầu năm 1948. Đó là một phép tính vi phân mở rộng, trong đó cả những hàm số có chỗ nhảy cũng lấy được đạo hàm. Ngoài toán học, ông còn một niềm say mê nữa là sưu tầm bướm, và bộ sưu tập của ông có hơn 20 000 mẫu. Ngày nay, đạo hàm trong lý thuyết của ông thường được viết bằng đa chỉ số, vì ở đó cũng chỉ cần biết lấy mấy lần, không cần biết theo thứ tự nào.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Laurent Schwartz", MacTutor.*
