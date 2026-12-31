---
title: Cánh cửa có hai dòng chữ
form: 2
quote: "Tôi chờ nước tắm lâu đến nỗi bắt đầu thấy thích chờ."
by: "Một vị khách, nói vọng ra từ sau tấm khăn"
---

Đến giờ ăn sáng, trên quầy đã có sáu tờ đơn đặt nước tắm, và tờ nào cũng hỏi sai câu.

Ta hỏi vòi thứ nhất sau 3 phút có bao nhiêu lít thì vòi trả lời được ngay: 20,09. Nhưng chẳng khách nào viết "Cho tôi một bồn tắm 3 phút". Ai cũng ghi mình cần bao nhiêu nước. Một bà có con chó nhỏ xin 2 lít cho chó tắm. Một ông thuyền trưởng, hễ tắm là rửa luôn cả thuyền, đòi một triệu lít. Alice chép các đơn vào bảng. Cô bé để trống cột cuối, cột ghi phút phải khóa vòi, và không ai biết điền gì vào đó.

## Một cột, mỗi ô một đáp số

Bác thợ ống nước lấy cây bút chì để tính ra, rồi hỏi hai câu. Số lít nào cũng có lúc đạt tới chứ? Và chỉ đạt tới một lần thôi chứ?

Nhiều nhất là một lần, vì nước luôn luôn dâng: mức nào đã qua thì không trở lại nữa. Và chắc chắn có lúc đạt tới, nhờ hai điều. Càng về sau nước càng cao, muốn cao bao nhiêu cũng có lúc tới. Càng lùi về trước nước càng thấp, muốn thấp bao nhiêu cũng có lúc gặp. Ở giữa, nước không nhảy bậc. Mà ở Chương 6, một dòng sông đi từ độ cao này đến độ cao kia không nhảy bậc thì phải qua mọi độ cao nằm giữa.

Vậy mỗi số lít *dương* ứng với đúng một thời điểm. Thời điểm ấy, tính bằng phút, gọi là **logarit tự nhiên** của số đó, viết là $\ln y$. (Nhiều sách gọi là logarit Nê-pe.) Bác thợ bước tới vòi thứ hai trên tường. Vòi này có một mặt số ghi lít và một cây kim chỉ phút. Việc của vòi chỉ có thế: đọc ngược vòi thứ nhất.

$$
\exp(\ln y)=y,\qquad \ln(\exp x)=x .
$$

| Đơn của ai | Số lít | Khóa vòi sau (phút) |
|:---|---:|---:|
| người xin một bình nước | 1 | 0 |
| con chó nhỏ | 2 | 0,693 |
| người ngâm chân | 3 | 1,099 |
| hai anh em sinh đôi, chung một bồn | 6 | 1,792 |
| vị khách tối qua | 100 | 4,605 |
| ông thuyền trưởng | 1 000 000 | 13,816 |

Bình nước thì dễ, vì trong bồn có sẵn 1 lít ngay từ đầu: $\ln1=0$. Còn $\ln e=1$, vì sau một phút có $e$ lít, khoảng 2,72.

![Hình 1. Đường cong của vòi thứ nhất, đọc ngược. Đi từ số lít sang đường cong, rồi đi xuống số phút.](figs/01-vi.svg)

Về sau còn thêm hai tờ giấy nữa. Một vị khách đặt bồn tắm 0 lít, ghi chú "xin cho khô". Một vị khác, chắc đang giận ai, đặt −5 lít. Vòi thứ hai không trả lời được cho hai vị này. Một phần mười lít thì có ở phút −2,3, một phần nghìn lít thì có ở phút −6,9, nhưng chưa lúc nào bồn có 0 lít, càng không có chuyện ít hơn thế. *Một số có logarit khi và chỉ khi số đó dương.*

![Hình 2. Vẫn đường cong ấy, nhưng số lít nằm trên trục ngang. Vòi thứ hai cho ta thấy hình này. Gần 0 lít, đường cong tụt xuống sâu hơn mọi mức, mà không bao giờ chạm vào trục đứng tại 0.](figs/02-vi.svg)

## Gấp mấy lần cũng chỉ trễ thêm một chút

Làm sao điền cho đủ cột mà không phải thử từng bồn? Hãy xem hai anh em sinh đôi. Sáu lít là hai lần ba lít. Con chó cần 2 lít, chờ 0,693 phút. Người ngâm chân cần 3 lít, chờ 1,099 phút. Ghép hai khoảng chờ lại thì theo công thức cộng của truyện trước, trong bồn có $\exp(\ln2+\ln3)=2\cdot3=6$ lít. Vậy

$$
\ln6=\ln2+\ln3=0{,}693+1{,}099=1{,}792 .
$$

Với hai số dương bất kì, ta cũng viết được đúng dòng ấy:

$$
\ln(xy)=\ln x+\ln y .
$$

Nhân số lít tức là cộng số phút. Với ông thuyền trưởng, ta lấy 10 lít, cần 2,303 phút, rồi nhân với 10 sáu lần: $6\cdot2{,}303$ là khoảng 13,8. Chia số lít thì là trừ số phút: $\frac xy$ nhân với $y$ ra $x$, nên $\ln\frac xy+\ln y=\ln x$, tức là $\ln\frac xy=\ln x-\ln y$. Vậy nửa lít nước có trong bồn ở phút $0-0{,}693$.

![Hình 3. Hai đoạn thước dây chia theo phút. Nối đoạn của số 2 với đoạn của số 3 thì tới đúng vạch của số 6.](figs/03-vi.svg)

Suốt hơn ba trăm năm, người ta làm những phép nhân dài theo cách này. Họ tra hai logarit trong một cuốn sách, cộng lại, rồi tra xem số nào có logarit bằng tổng đó. Cộng hai số dài chỉ mất một phút, còn nhân thì không.

## Cánh cửa

Trong hành lang sau quầy có một cái cửa hai cánh, cánh nào cũng có một dòng chữ. Cánh trái đề *Phải chờ bao lâu?* Cánh phải đề *Dưới đường cong có bao nhiêu?* Alice mở cánh trái. Oliver vốn ghét chờ đợi nên mở cánh phải. Sau mỗi cánh là một lối đi tối om, ngoằn ngoèo mấy khúc.

Câu hỏi của Alice là câu hỏi về thời gian: vòi mất bao lâu để từ 1 lít lên 2 lít? Cô có sẵn câu trả lời rồi, khoảng 0,6931 phút.

Còn Oliver thì gặp một bức tường. Trên tường vẽ một đường cong, ở phía trên điểm $t$ của sàn nhà thì cao $\frac1t$. Cậu phải đo phần diện tích nằm dưới đường cong, từ $t=1$ đến $t=2$. Cậu làm như ở Chương 10, ghép những dải hẹp nằm dưới đường cong và những dải hẹp trùm lên đường cong. Diện tích thật nằm giữa hai tổng:

| Số dải | Tổng các dải thấp | Tổng các dải cao |
|---:|---:|---:|
| 2 | 0,5833 | 0,8333 |
| 10 | 0,6688 | 0,7188 |
| 100 | 0,6907 | 0,6957 |
| 1000 | 0,6929 | 0,6934 |

![Hình 4. Mười dải thấp (đậm) nằm dưới và mười dải cao (nhạt) trùm lên đường cong có độ cao 1/t.](figs/04-vi.svg)

Rồi cả hai lối đi cùng ngoặt một lần cuối, và Alice với Oliver cộc đầu vào nhau. Hai bạn đang đứng trong cùng một cái tủ chật, mỗi người cầm một mẩu giấy. Giấy của Alice ghi 0,6931. Giấy của Oliver ghi "hơn 0,6929, kém 0,6934".

::: {.verse}
**Hai lối đi**

| Người đo phút, kẻ đo tường,
| Hai người hai ngả, cuối đường đụng nhau.
| Soi đèn đọc giấy hồi lâu,
| Hai con số ấy khác đâu mà tìm.
:::

## Vì sao chỉ có một cái tủ

Số của Alice nằm lọt giữa hai số của Oliver. Chuyện ấy vẫn có thể là tình cờ. Vậy ta hãy đi lại lối của Alice, tay cầm theo các dải của Oliver.

Lấy dải đầu tiên trong mười dải, từ 1 lít đến 1,1 lít. Vòi cần bao lâu để rót một phần mười lít này? Lưu lượng của vòi bằng số lít trong bồn, nên ở quãng này vòi chảy ít nhất 1 lít và nhiều nhất 1,1 lít mỗi phút. Chảy chậm nhất thì một phần mười lít cần $\frac{0{,}1}{1}=0{,}1$ phút. Chảy nhanh nhất thì cần $\frac{0{,}1}{1{,}1}$, khoảng 0,0909 phút. Thời gian thật nằm ở giữa. Mà 0,1 chính là diện tích dải cao đầu tiên của Oliver: rộng 0,1, cao $\frac11$. Còn 0,0909 là diện tích dải thấp đầu tiên: rộng 0,1, cao $\frac1{1{,}1}$.

Dải nào cũng như vậy. Khi trong bồn có $t$ lít, rót thêm một chút nước thì mất số phút bằng chỗ nước ấy chia cho $t$, hoặc ít hơn một tẹo, vì vòi mỗi lúc một chảy mạnh. *Mỗi chút chờ đợi là một dải hẹp dưới đường $\frac1t$.* Vậy tổng thời gian chờ nằm giữa tổng các dải thấp và tổng các dải cao, với 10 dải, với 1000 dải, với bao nhiêu dải cũng thế. Diện tích cũng nằm giữa đúng hai tổng ấy. Khoảng hở giữa hai tổng lại nhỏ bao nhiêu tùy ý, nên chỉ đủ chỗ cho một số. Thời gian chờ và diện tích là cùng một số. Để viết diện tích dưới đường $\frac1t$ từ 1 đến $x$, ta dùng ký hiệu của Chương 10: một chữ S kéo dài, nghĩa là "tổng", với hai đầu mút ghi ở chân và ở đỉnh. Đứng sau là một dải hẹp, cao $\frac1t$ và rộng $dt$:

$$
\ln x=\int_1^x\frac{dt}{t}\qquad\text{với } x>1 .
$$

Với $x$ nhỏ hơn 1 thì ta đi từ 1 sang trái, và diện tích mang dấu trừ, giống như những phút trước lúc bắt đầu.

Các dải còn cho ta biết đạo hàm của logarit. Khi có $t$ lít, muốn thêm một chút nước thì mất số phút bằng chỗ nước ấy chia cho $t$, tức là mỗi lít tốn $\frac1t$ phút:

$$
\ln' x=\frac1x .
$$

Lúc bồn có 1 lít, lít kế tiếp còn lâu mới tới. Lúc bồn có 1000 lít, lít kế tiếp chỉ mất chừng một phần nghìn phút.

## Những mảnh diện tích bằng nhau

Giờ thì người này có thể mượn lối đi của người kia. Alice biết rằng vòi đi từ 1 lên 2 lít, từ 2 lên 4 lít hay từ 4 lên 8 lít đều mất thời gian như nhau, vì lần nào cũng là gấp đôi. Vậy phần diện tích trên các quãng sàn ấy phải bằng nhau. Oliver thì nhìn là thấy: quãng từ 2 đến 4 rộng gấp đôi quãng từ 1 đến 2, còn đường cong ở đó chỉ cao bằng nửa.

![Hình 5. Ba mảnh diện tích dưới đường 1/t, mảnh nào cũng khoảng 0,693. Mảnh sau rộng gấp đôi và thấp bằng nửa mảnh trước.](figs/05-vi.svg)

Vậy $\ln x$ có dừng lại ở đâu không? Đường cong $\frac1t$ mỗi lúc một thấp, và Oliver dám cá rằng phần diện tích dưới đường ấy có giới hạn. Nhưng cứ gấp đôi một lần là được thêm 0,693, mà gấp đôi thì gấp mãi được. Sau một trăm lần gấp đôi, logarit lên tới khoảng 69. *Logarit không có trần*, có điều lên rất chậm.

Điều này giúp ích thật sự ở những chỗ con số trải từ rất nhỏ đến rất lớn. Độ to của âm thanh chẳng hạn được đo theo từng bậc: cứ mạnh gấp mười lần thì số đo cộng thêm một bậc. Nhờ vậy tiếng thì thầm và tiếng máy bay nằm gọn trên cùng một trang giấy.

## Con đường đã đi

![Hình 6. Hai lối cùng dẫn đến một số: đọc ngược vòi thứ nhất, và diện tích dưới đường 1/t.](figs/06-vi.svg)

::: {.verse}
**Bốn mươi hai giây**

| Một lít lên hai lít,
| Bốn mươi hai giây trôi.
| Hai lít lên bốn lít,
| Cũng từng ấy là rồi.
|
| Một triệu lít, nhiều ghê!
| Hai mươi lần gấp đôi.
| Thuyền trưởng đừng sốt ruột,
| Mười bốn phút mà thôi.
:::

Vị khách tối qua đã có đủ 100 lít nước sau 4 phút 36 giây. Khổ nỗi ông dốc cả chai xà phòng vào bồn. Bọt nở suốt đêm, suốt cả buổi sáng, cứ mỗi giờ lại nhiều gấp đôi, và đúng 12 giờ trưa bác thợ đong được một xô. Sau buổi trưa 2 giờ hay 3 giờ có bao nhiêu bọt thì ai cũng tính được. Thế còn sau $\sqrt2$ giờ?

## Bí mật toán học

> **Định nghĩa.** Với $y>0$, $\ln y$ là số thực $x$ duy nhất sao cho $\exp x=y$. Logarit tự nhiên $\ln$ chỉ xác định với số dương.
>
> **Các quy tắc.** Với $x,y>0$: $\ln(xy)=\ln x+\ln y$, $\ln\dfrac xy=\ln x-\ln y$, và $\ln(x^n)=n\ln x$ với mỗi số nguyên $n$.
>
> **Đạo hàm và diện tích.** $\ln'x=\dfrac1x$ và $\ln x=\displaystyle\int_1^x\frac{dt}{t}$ với $x>0$.
>
> **Tính chất.** $\ln$ liên tục, luôn tăng, và nhận mỗi giá trị thực đúng một lần.

Cách đọc các ký hiệu: $\ln$ đọc là "logarit tự nhiên của". Ký hiệu $\int_1^x\frac{dt}t$ là diện tích dưới đường $\frac1t$ từ 1 đến $x$, như ở Chương 10. Với $x<1$ thì đó là diện tích từ $x$ đến 1, mang dấu trừ.

Còn một cách chứng minh thứ hai, không cần đến các dải. Đạo hàm của hàm ngược bằng 1 chia cho đạo hàm của hàm ban đầu, nên $\ln'y=\frac1{\exp(\ln y)}=\frac1y$. Diện tích tính đến $x$ cũng có đạo hàm $\frac1x$, theo định lý cơ bản ở Chương 11. Hai hàm có cùng đạo hàm thì hơn kém nhau một hằng số (Chương 8), mà tại 1 cả hai đều bằng 0.

Có những cuốn sách bắt đầu từ diện tích. Người ta *định nghĩa* $\ln x$ là diện tích dưới đường $\frac1t$, rồi định nghĩa vòi thứ nhất là hàm ngược. Đi đường nào cũng tới cùng một bức tường.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\ln$ là hàm ngược của $\exp$ | Đơn đặt bằng lít, trả lời bằng phút | Giải phương trình $e^x=y$ |
| Chỉ với $y>0$ | Bồn tắm khô không có phút nào | Biết khi nào được viết $\ln$ |
| $\ln(xy)=\ln x+\ln y$ | Hai đoạn thước dây nối nhau | Đổi phép nhân thành phép cộng |
| $\ln x=\int_1^x\frac{dt}{t}$ | Hai lối đi, một cái tủ | Tích phân của $\frac1t$ |
| $\ln'x=\frac1x$ | Lít thứ một nghìn tới trong nháy mắt | Đạo hàm của mọi thứ có $\ln$ |
| Không có trần, nhưng chậm | Lần gấp đôi nào cũng chờ như nhau | Thang đo cho số rất nhỏ và rất lớn |

## Thử nghĩ xem

1. Bạn biết $\ln2=0{,}693$ và $\ln3=1{,}099$. Khi nào vòi được 12 lít, và lúc nào trong bồn có $\frac32$ lít?
2. Vì sao $\ln x$ không vượt quá $x-1$ với mọi $x>1$? Hãy nghĩ đến phần diện tích và một hình chữ nhật.
3. Oliver cộng $1+\frac12+\frac13+\cdots+\frac1{1000}$. Các số này là những dải nào ở dưới hay ở trên đường cong $\frac1t$, và tổng phải vào khoảng bao nhiêu?

::: {.answers}
**Lời giải.** 1. $12=2\cdot2\cdot3$, nên thời gian là $0{,}693+0{,}693+1{,}099=2{,}485$ phút. Với $\frac32$ lít thì là $1{,}099-0{,}693$, khoảng 0,406 phút. (Lấy nhiều chữ số hơn: 0,4055.) 2. Từ 1 đến $x$, đường cong $\frac1t$ cao nhất là 1. Vì thế phần diện tích bên dưới nằm lọt trong hình chữ nhật rộng $x-1$, cao 1. 3. Đó là các dải cao có bề rộng 1: số $\frac1k$ đứng trên quãng sàn từ $k$ đến $k+1$. Vậy tổng lớn hơn $\ln1001$, khoảng 6,91. Đẩy mỗi dải sang trái một đơn vị thì, trừ dải đầu tiên, dải nào cũng thành dải thấp, nên tổng nhỏ hơn $1+\ln1000$, khoảng 7,91. Tổng thật là 7,49. Tổng điều hòa ở Chương 4 không có trần và $\ln$ không có trần, hai điều ấy là một.
:::

## Ghi chú lịch sử

**Một khắc đồng hồ.** John Napier, lãnh chúa Merchiston ở Scotland, công bố logarit của mình năm 1614. Mùa hè năm 1615, Henry Briggs đi từ London đến Edinburgh để gặp ông, một chuyến đi mất ít nhất bốn ngày. Một bản kể xưa thuật lại cuộc gặp: gần một khắc, tức mười lăm phút, trôi qua, hai người chỉ nhìn nhau đầy thán phục, chưa ai nói tiếng nào. Rồi họ thống nhất làm những bảng tốt hơn, trong đó logarit của 1 là 0. Một chuyện khác kể rằng Napier từng nhờ bác thợ xay gần nhà cho cối dừng lại, vì tiếng lách cách làm đứt mạch suy nghĩ của ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Napier", MacTutor History of Mathematics, Đại học St Andrews.*

**Cuốn sách 1250 trang.** Tu sĩ dòng Tên Gregorius Saint-Vincent muốn dùng thước kẻ và compa dựng một hình vuông có diện tích bằng hình tròn. Cuốn sách của ông về việc này ra năm 1647, dày hơn 1200 trang. Chứng minh trong đó sai: Huygens tìm thấy lỗi ở trang 1121. Nhưng cũng chính cuốn sách ấy cho thấy các mảnh diện tích dưới đường $\frac1t$, tức đường hypebol, bằng nhau khi hai đầu mút được nhân với cùng một số. Học trò của ông là Alphonse Antonio de Sarasa đã nhận ra những diện tích như thế xử sự giống logarit.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gregorius Saint-Vincent", MacTutor History of Mathematics, Đại học St Andrews.*
