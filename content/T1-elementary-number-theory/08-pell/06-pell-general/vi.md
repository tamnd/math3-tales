---
title: Thiếu một lại là câu hỏi khác
form: 2
quote: "Tôi bận lắm. Cái gì tôi cũng đọc nửa đầu, còn nửa sau thì đoán."
by: "Người anh cả, trong một bức thư mà chính anh cũng chưa đọc hết"
---

Người anh cả đẩy một chiếc xe cút kít lên đồi, và trên xe toàn là giấy. Anh vốn không tin gì mấy vào tháp với bánh xe, và suốt mười một ngày, cứ lúc nào không ai cần đến là anh lại vào phòng ngồi tính. Anh thử cạnh thửa ruộng nhỏ bằng $1$ trên tờ thứ nhất, bằng $2$ trên tờ thứ hai, cứ thế mãi, và đến tờ $3805$ thì tìm ra. Thửa ruộng lớn phải dài $29\,718$ mét. Anh xin nhận phần thừa kế và xin một bữa ăn.

Bà công chứng viên tính: một bên là $29\,718^2=883\,159\,524$, bên kia là $61\cdot3805^2=883\,159\,525$. Rồi bà đọc to bản di chúc, hai lần. Thửa ruộng lớn phải rộng hơn một mét vuông. Thửa của anh lại hẹp hơn một mét vuông. Anh chỉ đọc di chúc có một lần, mà lại đọc vội.

![Hình 1. Cũng chênh lệch ấy với hai thửa ruộng nhỏ. Bên trái thừa một mét vuông, bên phải thiếu một.](figs/01-vi.svg)

Anh không cho đó là chuyện quan trọng. Thừa một hay thiếu một thì cũng thế, anh nói. Oliver đồng tình. Nếu thừa một lúc nào cũng có đáp số thì thiếu một chắc cũng vậy. Có đúng thế không? Và một xe đầy những phép tính đúng mà trả lời nhầm câu hỏi thì chỉ để nhóm bếp thôi sao?

## Ba thửa ruộng nói không

Nói theo cách của ta, người anh cả đã tìm được một cặp có độ lệch $-1$. Phương trình của anh là $x^2-dy^2=-1$, gọi là **phương trình Pell âm**, có sách gọi là phương trình Pell loại II.

Alice muốn thử với ít ruộng hơn. Với hai thửa thì được ngay: $1-2=-1$ và $49-50=-1$. Với ba thửa, cô thử cạnh nhỏ từ $1$ đến $20$ mà không thấy gì. Thế là cô hỏi: nếu chia hình vuông lớn thành từng nhóm ba mét vuông thì còn dư bao nhiêu?

Độ lệch $-1$ nghĩa là $x^2+1=3y^2$. Vậy $x^2+1$ phải là bội của $3$. Mà số nguyên nào cũng hoặc là bội của $3$, hoặc hơn một bội của $3$ một đơn vị, hoặc hơn hai đơn vị. Chỉ có ba trường hợp, không có trường hợp thứ tư:

| $x$ chia 3 dư | $x^2$ chia 3 dư | $x^2+1$ chia 3 dư |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 1 | 2 |
| 2 | 1 | 2 |

Cột cuối cần có một số $0$ mà không có. Vậy không thửa ruộng lớn nào vừa cả, dài $20$ mét cũng không, dài một trăm triệu mét cũng không. Mọi số $x$ đều nằm trong ba dòng ấy.

Cũng ba dòng ấy cấm luôn $6$, $15$ và mọi bội của $3$, vì khi đó $x^2+1$ lại phải là bội của $3$. Số $4$ cũng tương tự. Số chính phương chia $4$ dư $0$ hoặc $1$, mà ta lại cần dư $3$. Nhưng với $5$ thì không cấm được: $2^2+1=5$.

![Hình 2. Màu xanh là các số dư mà số chính phương có thể để lại. Khung cam là số dư ta cần. Với 3, 4 và 7, khung ấy trống.](figs/02-vi.svg)

Những số nguyên tố nào thì cấm? Phải hỏi: với số nguyên tố $p$ nào thì có một bình phương $x^2$ sao cho $x^2+1$ chia hết cho $p$? Khi ấy $x^2$ kém một bội của $p$ đúng một đơn vị, và người ta nói nó chia $p$ dư $-1$. Với $5$ thì đó là $4$, với $13$ thì đó là $12=25-13$. Một truyện trước về số dư của các bình phương đã cho biết: số nguyên tố nào chia $4$ dư $1$ cũng có một bình phương như thế, còn số nguyên tố chia $4$ dư $3$ thì không bao giờ có. Vậy ta gọi $d$ là số **bị cấm** nếu nó chia hết cho $4$, hoặc chia hết cho một số nguyên tố chia $4$ dư $3$ như $3$, $7$, $11$ hay $19$. Với những số ấy, câu hỏi đã xong hẳn.

Còn với thừa một thì không có cái cớ nào như vậy. Cặp $(1;\ 0)$ lúc nào cũng thỏa mãn phương trình ấy, nên không số dư nào phản đối được.

## Không ai phản đối chưa phải là được

Alice kẻ một cái bảng ghi các số đến $100$. Cô gạch các số chính phương và các số bị cấm, còn lại hai mươi mốt số. Oliver nói không có gì phản đối chúng, vậy là được. Cậu bắt đầu đi tìm các cặp, và tìm được cho $2$, cho $5$, cho $10$, cho $13$. Đến số $34$ thì cậu không tìm ra, mà trời đã tối.

![Hình 3. Các số đến 100. Màu cam: có đáp số thiếu một. Trắng có gạch chéo: bị số dư cấm. Xám: số chính phương. Riêng số 34 màu xanh, có khung đậm.](figs/03-vi.svg)

Ta có thể hỏi ngọn tháp. Ở cuối mỗi vòng, độ lệch là $1$ hoặc $-1$, và chỉ ở những chỗ ấy mới có. Mà từ tầng này sang tầng kế, độ lệch trên ngọn tháp lại đổi dấu, bắt đầu từ phía âm. Vậy tất cả là do số tầng của một vòng:

![Hình 4. Độ lệch theo từng tầng của 29 và của 34, vẽ hai vòng. Một vòng của 29 có năm tầng, một vòng của 34 có bốn.](figs/04-vi.svg)

Với $29$, một vòng có năm tầng. Âm, dương, âm, dương, âm: tầng thứ năm ở phía âm, và ở đó là $-1$ với cặp $(70;\ 13)$. Với $34$, một vòng có bốn tầng. Tầng thứ tư ở phía dương, tầng thứ tám và thứ mười hai cũng vậy. Vòng nào cũng kết thúc ở phía dương. Mà ngọn tháp cho thấy mọi đáp số của $1$ và của $-1$, nên với $34$ thì không có đáp số nào.

**Có đáp số với độ lệch $-1$ khi và chỉ khi độ dài của vòng là số lẻ.** Độ dài ấy chính là chu kỳ mà ta đã biết ở ngọn tháp. Thử số dư thì không thấy được điều này. Phép thử ấy chỉ biết nói "không", chẳng bao giờ nói được "có".

| Ta biết gì về $d$ | Suy ra gì về độ lệch $-1$ | Ví dụ |
|---|---|---|
| Chia hết cho $4$ hoặc cho một số nguyên tố chia $4$ dư $3$ | Không có đáp số | 3; 7; 12; 60 |
| Không có ước như thế, nhưng chu kỳ chẵn | Vẫn không có đáp số | 34 |
| Chu kỳ lẻ | Có vô số đáp số | 2; 13; 29; 61 |

Với các số nguyên tố chia $4$ dư $1$, chu kỳ luôn lẻ. $61$ là một số như vậy. Cuốn cẩm nang có chứng minh, còn ở đây ta tạm tin.

::: {.verse}
**Thiếu một**

| "Thừa hay thiếu một, khác gì?"
| Anh vừa lớn tiếng vừa đi đẩy xe.
| Bà rằng: "Đọc lại mà nghe,
| Ruộng ba thửa ấy chẳng hề có đâu."
|
| Anh nài: "Thử nữa thật lâu!"
| "Ba mươi bốn cũng trước sau không thành."
| "Sáu mươi mốt?" "Tính đúng rành,
| Nhưng đâu phải số ông dành trong thư."
|
| "Mười ngày lẻ một, mệt nhừ!"
| "Một đêm học đọc, từ từ là xong."
:::

## Tờ giấy nhầm đáng giá bao nhiêu

May mà người cháu thứ hai kịp rút một tờ trước khi cả xe vào bếp. Anh bình phương cặp số ấy. Các độ lệch nhân với nhau, mà $(-1)\cdot(-1)=1$:

$$(29\,718+3805\sqrt{61})^2=1\,766\,319\,049+226\,153\,980\sqrt{61}$$

Con số khổng lồ hiện ra sau đúng một phép nhân. Cặp nào thiếu một cũng cho ta một cặp thừa một. Còn đường ngược lại thì đóng, với $34$ và với phần lớn các số khác.

Hơn nữa, đó còn là số nhỏ nhất trong các đáp số thừa một. Gọi $\eta$ là số đứng sau cặp nhỏ nhất có độ lệch $-1$, và $\varepsilon$ là hạt giống của độ lệch $1$. Hai chữ ấy đọc là ê-ta và ép-xi-lon. Trước hết, $\eta$ nhỏ hơn $\varepsilon$. Nếu không, ta chia $\eta$ cho $\varepsilon$. Kết quả $\gamma$, đọc là gam-ma, lớn hơn $1$ và có độ lệch $-1$, nên hình trong gương của nó là $-1/\gamma$, nằm giữa $-1$ và $0$. Tổng và hiệu của hai số đều lớn hơn $0$. Vậy $\gamma$ thuộc về một cặp có $x$ và $y$ lớn hơn $0$, và cặp ấy lại nhỏ hơn cặp nhỏ nhất. Điều đó không thể có. Vậy $\eta^2$ nhỏ hơn $\varepsilon^2$. Nhưng $\eta^2$ có độ lệch $1$, nên là một lũy thừa của $\varepsilon$, mà dưới $\varepsilon^2$ thì chỉ có chính $\varepsilon$.

![Hình 5. Cây thước của số 61. Đáp số thiếu một đứng đúng giữa hai đáp số thừa một.](figs/05-vi.svg)

Vậy số khổng lồ $1\,766\,319\,049$ sinh ra từ một phép bình phương, còn số của người anh cả có năm chữ số, chỉ dài bằng một nửa.

## Bảy mét vuông và hai gia đình

Người em út không cần thừa một mét vuông. Anh cần thừa bảy, để làm cái chuồng chó, và anh chỉ có hai thửa ruộng nhỏ. Vậy anh phải giải $x^2-2y^2=7$.

Anh tìm ra $(3;\ 1)$ rất nhanh, vì $9-2=7$. Hạt giống cho hai thửa ruộng là $(3;\ 2)$, ứng với số $3+2\sqrt2$ và độ lệch $1$. Cưới một đáp số với hạt giống thì độ lệch không đổi, vì $7\cdot1=7$. Vậy từ $(3;\ 1)$ sinh ra cả một gia đình: trước là $(13;\ 9)$, rồi $(75;\ 53)$. Anh tưởng thế là hết. Nhưng bà công chứng viên vốn hay nhìn lại lần thứ hai, và bà chỉ vào $(5;\ 3)$. $25-18=7$. Đó là một đáp số, mà không có trong gia đình kia. Nó có gia đình riêng, gồm $(27;\ 19)$ và $(157;\ 111)$. Còn bao nhiêu gia đình nữa?

Ta làm như đã làm với người lạ. Ta chia cho hạt giống, mỗi lần nhỏ đi $5{,}83$ lần, đến khi số ấy lọt vào một cửa sổ rộng đúng một bước. Lần này cho cửa sổ bắt đầu ở $\sqrt7$, khoảng $2{,}65$, và kết thúc ở $15{,}42$. Mép phải của nó gấp $5{,}83$ lần mép trái. Một gia đình đi từ bên phải sang bằng những bước như thế thì không thể nhảy qua cửa sổ, cũng không thể đặt chân vào đó hai lần. Vậy mỗi gia đình có đúng một thành viên trong cửa sổ. Bây giờ ta nhìn vào trong. Các số $x+y\sqrt2$ ở đó ít nhất bằng $\sqrt7$, nên hình trong gương $x-y\sqrt2$, tức là $7$ chia cho chúng, nằm giữa $0$ và $\sqrt7$. Hiệu của hai số là $2y\sqrt2$, khoảng $2{,}83\,y$. Hiệu ấy không âm và nhỏ hơn $15{,}42$. Mà $15{,}42/2{,}83$ vào khoảng $5{,}45$, nên $y$ nhiều nhất là $5$. Ta thử được hết:

| $y$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| $7+2y^2$ | 7 | **9** | 15 | **25** | 39 | 57 |

Có hai số chính phương, vậy có hai gia đình, và không có gia đình thứ ba.

![Hình 6. Mọi đáp số của phương trình có số 7 trên cây thước. Mỗi gia đình có một thành viên trong cửa sổ.](figs/06-vi.svg)

Đặt số nào vào vế phải thì cũng thế. Cửa sổ là hữu hạn, nên chỉ có hữu hạn gia đình. Có thể là một, là hai hay nhiều hơn nữa, cũng có thể không có gia đình nào. Giả sử người em út xin thừa ba mét vuông thì chỉ phải thử $y=0;\ 1;\ 2;\ 3$. Khi đó $3+2y^2$ là $3$; $5$; $11$; $21$, không có số chính phương nào. Cửa sổ trống nghĩa là không ở đâu có đáp số.

## Con đường đã đi

![Hình 7. Từ một lần đọc nhầm đến mọi vế phải.](figs/07-vi.svg)

Người anh cả được một bát súp. Tờ giấy cuối của anh được kẹp vào bản di chúc, còn $3804$ tờ kia thì vào bếp. Bà công chứng viên dán lên chiếc xe cút kít một mẩu giấy:

::: {.verse}
**Dán trên xe cút kít**

| Trước tiên hỏi số dư,
| Nó lắc thì là hết.
| Nó không lắc, từ từ,
| Được hay không, chưa biết.
|
| Hãy đếm tầng một vòng,
| Lẻ thì âm một hiện.
| Bình phương lên là xong,
| Thừa một ra, thật tiện.
|
| Bảy mét cho chuồng chó,
| Tìm trong cửa sổ thôi.
| Ai ngồi trong khung đó
| Là đủ mặt mọi người.
:::

Lúc kẹp tờ giấy, bà lật mặt sau bản di chúc. Trước đó chưa ai làm việc này, kể cả bà. Mặt sau cũng có chữ, vẫn nét chữ của ông lão, nhưng không nói về ruộng. Nó nói về bò. "Có câu hỏi nào," dòng đầu viết, "nghe thì nhỏ mà lại cần một con số khổng lồ?"

## Bí mật toán học

> **Định lý.** Cho $d>0$ là số nguyên không phải số chính phương, và $\varepsilon$ là nghiệm cơ bản của $x^2-d\,y^2=1$.
>
> **1.** Phương trình $x^2-d\,y^2=-1$ có nghiệm nguyên khi và chỉ khi chu kỳ của $\sqrt d$ có độ dài lẻ. Nếu $\eta$ là nghiệm nhỏ nhất của nó với $x,y>0$ thì $\eta^2=\varepsilon$.
>
> **2.** Nếu $d$ chia hết cho $4$, hoặc chia hết cho một số nguyên tố chia $4$ dư $3$, thì $x^2-d\,y^2=-1$ vô nghiệm. Chiều ngược lại sai, chẳng hạn với $d=34$.
>
> **3.** Cho $N\neq0$. Mỗi nghiệm $x+y\sqrt d>0$ của $x^2-d\,y^2=N$ viết được dưới dạng $\beta\,\varepsilon^n$ với đúng một số nguyên $n$ và đúng một nghiệm $\beta$ trong cửa sổ
>
> $$\sqrt{|N|}\le\beta<\varepsilon\sqrt{|N|}$$
>
> Cửa sổ chỉ chứa hữu hạn nghiệm, mỗi gia đình một nghiệm.

Cách đọc các ký hiệu: $\eta$, đọc là ê-ta, và $\beta$, đọc là bê-ta, lại là những số dạng $x+y\sqrt d$. "Khi và chỉ khi" nói hai điều: chu kỳ lẻ thì có nghiệm, và chu kỳ không lẻ thì không có. $|N|$ là $N$ bỏ dấu. Các nghiệm với $x+y\sqrt d<0$ cũng là những nghiệm ấy, chỉ đổi dấu cả hai số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hỏi số dư trước | Khung cam trống | Chứng minh "vô nghiệm" cho mọi số chỉ trong vài dòng |
| Vòng chẵn hay lẻ | Âm, dương, âm | Biết ngay thiếu một có đáp số hay không |
| Không ai phản đối chưa phải là được | Số 34 lẻ loi | Không tin quá vào phép thử chỉ biết nói không |
| Bình phương đáp số của $-1$ | Các vạch ở chính giữa | Có đáp số nhỏ nhất của $+1$ từ những số ngắn bằng một nửa |
| Cửa sổ rộng một bước | Mỗi gia đình một người | Tìm mọi đáp số cho vế phải bất kỳ |

## Thử nghĩ xem

1. Vì sao $x^2-12y^2=-1$ không có đáp số? Hãy nêu hai lý do khác nhau.
2. Với $17$, một vòng chỉ có một tầng. Điều này nói gì về độ lệch $-1$? Hãy tìm cặp nhỏ nhất, rồi từ nó làm ra cặp nhỏ nhất có độ lệch $1$.
3. Có người tìm được một đáp số của $x^2-2y^2=N$ với một số $N$ nào đó. Khi ấy người đó có bao nhiêu đáp số? Có chắc là đã biết hết không?

::: {.answers}
**Lời giải.** 1. $x^2+1$ phải là bội của $12$, tức là của cả $3$ và $4$. Điều nào cũng không thể: một số chính phương cộng $1$ chia $3$ dư $1$ hoặc $2$, và chia $4$ cũng dư $1$ hoặc $2$. 2. Một là số lẻ, vậy có đáp số: $4^2-17\cdot1^2=-1$. Bình phương của $4+\sqrt{17}$ là $33+8\sqrt{17}$, và $33^2-17\cdot64=1$. 3. Vô số, vì có thể nhân với các lũy thừa của $3+2\sqrt2$. Nhưng người đó mới biết một gia đình. Muốn biết các gia đình khác thì phải nhìn qua cửa sổ.
:::

## Ghi chú lịch sử

**Bao nhiêu phần được?** Lấy các số $d$ mà không số dư nào phản đối. Trong đó bao nhiêu phần có đáp số cho phương trình với $-1$? Năm 1993, nhà toán học Hà Lan Peter Stevenhagen đưa ra một công thức và dự đoán vào khoảng $58$ phần trăm. Ông không nghĩ sẽ sớm được thấy chứng minh. Năm 2022, Peter Koymans và Carlo Pagano chứng minh được. Trên cái bảng nhỏ trong truyện thì được hai mươi trên hai mươi mốt, vậy cái bảng không cho biết chuyện gì xảy ra với các số lớn.

*Nguồn: J. Cepelewicz, "Mathematicians Crack a Simple but Stubborn Class of Equations", Quanta Magazine, 10/8/2022.*

**Số ba trăm mười ba của Frenicle.** Khi Frenicle hỏi đáp số cho $313$ thửa ruộng, Brouncker gửi cho ông hai số, một số $16$ chữ số và một số $17$ chữ số. Giờ thì ta biết một cặp như thế từ đâu ra. $313$ là số nguyên tố chia $4$ dư $1$, nên thiếu một cũng có đáp số. Cặp nhỏ nhất là $(126\,862\,368;\ 7\,170\,685)$, và bình phương nó lên thì được đúng hai số trong thư của Brouncker. Phép tính này là của chúng tôi. Nguồn chỉ kể rằng ông đã gửi gì.

*Nguồn: MacTutor, "Pell's equation", về bức thư.*
