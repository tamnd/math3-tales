---
title: Bác thợ làm bánh nhận tám tấm bìa
form: 2
quote: "Xúc xắc hôm qua, bán nửa giá. Các mặt hơi cứng một chút."
by: "Tấm biển trong tủ kính của bác thợ làm bánh, sáng thứ Bảy"
---

Hôm thứ Sáu, ông giữ kho không đợi đến tối. Ăn sáng xong ông bắt tay vào đống thư mới, và trước giờ trà thì trả lời xong cả trăm lá, $47$ lá "có lẽ có", $53$ lá "có lẽ không". Uống trà xong thì bác thợ làm bánh bước vào kho lưu trữ. Một tay bác ôm ổ bánh mì, tay kia ôm khung ảnh, và trong khung là câu trả lời bác nhận được: "có lẽ có". Bác muốn hỏi câu ấy còn hiệu lực không.

Ông giữ kho bảo còn, và bác treo khung ảnh lên tường cho đến hết buổi tối. Alice thì đang mong một người như bác. Hôm thứ Năm cánh cửa tủ rơi ra, bác không có mặt, và tấm biển mới trên cửa bác cũng chưa đọc. Oliver bèn đứng chắn trước tấm biển, dang rộng hai tay. Alice đặt tám tấm bìa lên bàn và chỉ cho bác cách nhân.

Họ ngồi đến nửa đêm. Trang này kể lại những việc họ đã làm, để bạn cũng làm được.

![Hình 1. Tám tấm bìa, một ổ bánh mì, một câu trả lời đóng khung. Oliver che tấm biển ghi các mặt xúc xắc.](figs/01-vi.svg)

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: xúc xắc bằng giấy

Bạn cần giấy, kéo, bút và hai cái cốc. Viết mỗi thừa số sau đây lên hai tấm bìa, như vậy có tám tấm:

$$s\qquad 1+s\qquad 1+s+s^2\qquad 1-s+s^2$$

Ở truyện 9.5, cả tám tấm nhân lại là móc áo của tổng hai con xúc xắc thường, nếu bỏ thừa số $\frac1{36}$. Mỗi con cần một tấm $s$, vì không mặt nào ghi số 0. Sáu tấm kia bạn được chia cho hai con thế nào tùy ý. Tích của một nhóm là móc áo của con xúc xắc ấy, và các thẻ đếm số mặt.

Lần này ta bỏ bớt một quy định. Ở truyện 9.5, mỗi con phải có sáu mặt. Bây giờ một con có bao nhiêu mặt cũng được, miễn là các mặt có khả năng như nhau. Con xúc xắc chín mặt thì khó đẽo, nhưng một cái cốc đựng chín mẩu giấy cũng làm được đúng việc ấy.

Ta nhân bằng những dãy số. Bắt đầu với tấm $s$: số $1$ trên mấu $1$. Gặp tấm $1+s$ thì viết lại dãy đang có, viết thêm một lần nữa lùi sang phải một mấu, rồi cộng. Gặp tấm $1+s+s^2$ thì viết ba lần, mỗi lần lùi thêm một mấu. Gặp tấm $1-s+s^2$ thì cũng viết ba lần, nhưng trừ dãy ở giữa chứ không cộng. Đây là hai cách chia đã tính sẵn cho bạn:

| Các tấm bìa của xúc xắc 1, ngoài tấm $s$ | Các thẻ, từ mấu 1 trở đi | Đó là gì |
|---|---|---|
| $1+s$ | 1, 1 | Con xúc xắc có hai mặt $1$ và $2$ |
| $1+s$, và hai tấm $1-s+s^2$ | 1, −1, 1, 1, −1, 1 | Không phải xúc xắc: mặt $2$ xuất hiện $-1$ lần, mặt $5$ cũng thế |

Ở dòng đầu, mọi tấm bìa còn lại thuộc về xúc xắc 2. Các thẻ của xúc xắc 2 là $1,1,2,2,3,3,2,2,1,1$ trên các mấu từ $1$ đến $10$. Vậy có $18$ mặt, và $2\cdot18=36$ cặp, bằng với hai con xúc xắc thường. Tổng $7$ do $1+6$ tạo ra ba cách, do $2+5$ tạo ra ba cách, cộng lại là sáu, đúng như phải thế.

Giờ đến lượt bạn. Có con xúc xắc nào có đúng bốn mặt không? Và có tất cả bao nhiêu cặp xúc xắc khác nhau, nếu mỗi con có ít nhất hai mặt? Hãy đoán một con số và ghi ra giấy trước đã.

::: {.play #factor-cards}
![Hình 2. Dòng đầu của bảng: xúc xắc 1 có hai mặt 1 và 2, xúc xắc 2 có 18 mặt.](figs/02-vi.svg)

Làm trên giấy: giá trị của tấm bìa tại $s=1$ cho biết số mặt tăng lên mấy lần. Với $1+s$ là $2$, với $1+s+s^2$ là $3$, với $1-s+s^2$ là $1$. Vậy hãy chọn số mặt trước, rồi thử đặt các tấm $1-s+s^2$ vào từng chỗ, xem có còn dấu trừ nào không. Đổi chỗ hai con trong một cặp thì vẫn tính là một cặp.
:::

Khi đã có một cặp, bạn ghi các mặt của mỗi con lên những mẩu giấy và bỏ vào hai cốc. Rồi rút mỗi cốc một mẩu, cộng lại, bỏ trả vào. Ai chỉ được nghe các tổng thì không phân biệt nổi hai cái cốc của bạn với hai con xúc xắc thường.

### Thí nghiệm thứ hai: hai mươi gia đình hạt đậu

Bạn cần hai đồng xu, một túi đậu và một buổi tối kiên nhẫn. Một hạt đậu là người đầu tiên của cuốn gia phả. Tung hai đồng xu cho hạt ấy. Hai mặt ngửa nghĩa là không có con nào mang họ, hai mặt sấp là có một, một ngửa một sấp là có hai. Đó chính là bảng $\frac14$, $\frac14$, $\frac12$ của nhà Quince ở truyện 9.3. Đặt bấy nhiêu hạt lên trang sau, rồi lại tung cho từng hạt.

Cứ thế cho đến khi có một trang trống, hoặc một trang có hơn mười hạt. Khi ấy bạn được dừng: một dòng họ có $11$ người chỉ tắt với xác suất $\left(\frac12\right)^{11}$, chưa tới một phần hai nghìn. Hãy làm cho hai mươi gia đình. Trước khi bắt đầu, hãy đoán xem bạn sẽ phải buộc dải ruy băng vào mấy cuốn gia phả.

Cột thứ hai của bảng lấy từ cái cầu thang ở truyện 9.3, nhân với $20$. Cột thứ ba là một buổi tối.

| Số trang sau trang đầu | Số gia đình đã tắt, theo phép tính | Một buổi tối |
|---:|---:|---:|
| 1 | 5,0 | 5 |
| 2 | 6,9 | 7 |
| 3 | 7,9 | 8 |
| 4 | 8,5 | 10 |
| 5 | 9,0 | 10 |
| 6 | 9,2 | 11 |
| cuối cùng | 10 | 11 |

(Ở trang này máy tính tung đồng xu thay người, bằng số ngẫu nhiên. Máy làm mười một buổi tối như thế, bảng ghi một buổi trong số đó. Ở những buổi kia, con số cuối cùng nằm từ $5$ đến $15$, nên bạn ra số nào cũng đừng ngạc nhiên.)

![Hình 3. Hai mươi gia đình của buổi tối ấy. Mỗi hàng là một cuốn gia phả, mỗi hình vuông là một trang kèm số người, hình đen là trang trống.](figs/03-vi.svg)

Hình vẽ cho thấy vì sao qua vài trang thì mối nguy gần như đã hết. Dòng họ nào tắt thì phần lớn tắt sớm, khi còn ít người. Những dòng họ kia đã đông lên, trang nào cũng kín.

Sau đó ông giữ kho đòi một gia đình khác. *Xác suất để dòng họ tắt phải đúng bằng một phần ba. Gia đình ấy cần bảng nào?* Bạn được chọn xác suất không có con và xác suất có hai con, phần còn lại là xác suất có một con. Hãy đoán trước: muốn được như vậy thì cần nhiều người có một con, hay ít?

::: {.play #family-curve}
![Hình 4. Đường cong của nhà Quince, đường chéo, và cầu thang đi đến chỗ gặp đầu tiên.](figs/04-vi.svg)

Làm trên giấy: chọn một bảng rồi tính $G(s)$ tại $s=\frac13$. Nếu kết quả lại là $\frac13$ thì đường cong gặp đường chéo ở đó. Nếu chỉ dùng các nấc $0{,}05$ thì có đúng năm bảng như thế. Hãy tìm hai bảng rồi so sánh chúng.
:::

### Thí nghiệm thứ ba: máy tính làm tủ áo

Bạn cần một chiếc máy tính hiện được mười hai chữ số, và một người thích giữ bí mật.

Tại $s=100$, móc áo $1+s$ của một đồng xu, bỏ thừa số $\frac12$, là $101$. Các lũy thừa của số này đếm số cách của nhiều đồng xu:

| Số đồng xu | Bấm | Màn hình | Mỗi mấu hai chữ số |
|---:|---|---:|---|
| 2 | $101\cdot101$ | 10 201 | 1, 2, 1 |
| 3 | $101\cdot101\cdot101$ | 1 030 301 | 1, 3, 3, 1 |
| 4 | $101\cdot101\cdot101\cdot101$ | 104 060 401 | 1, 4, 6, 4, 1 |

![Hình 5. Màn hình của bốn đồng xu là một thanh có năm mấu, mỗi mấu có hai chỗ cho chữ số. Số 0 đứng đầu không hiện ra, nên mấu đầu tiên là 1 chứ không phải 01.](figs/05-vi.svg)

Vì sao lại là $101$ mà không phải $11$? Với bốn đồng xu thì $11$ cũng được, vì $11^4=14\,641$. Bạn thử $11^5$ xem. Trục trặc ở đâu, và các số đúng cho năm đồng xu là gì?

Nửa sau là một trò cho hai người. Bạn bỏ ba mẩu giấy ghi $1,1,2$ vào một cốc. Người bạn kia bỏ bốn mẩu giấy vào cốc thứ hai, ghi các số từ $1$ đến $4$, và không cho bạn xem. Lấy mỗi cốc một mẩu thì ghép được $3\cdot4=12$ cặp. Người ấy chỉ nói cho bạn biết trong số đó mỗi tổng có mấy cặp:

| Tổng | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Số cặp | 2 | 5 | 2 | 2 | 1 |

Viết các số cặp thành chữ số, từ tổng $6$ xuống tổng $2$, ta được $12252$. Cốc của bạn cũng viết như thế, từ số $2$ xuống số $1$. Bạn có một mẩu ghi $2$ và hai mẩu ghi $1$, vậy ta được $12$. Trong cốc kia có gì? Móc áo của tổng là một tích, nên chỉ một phép chia là biết.

Các mẩu giấy bắt đầu từ $1$, các tổng lại bắt đầu từ $2$, sao các hàng vẫn khớp? Chữ số cuối của mỗi cốc ứng với số $1$, chữ số cuối của dãy tổng ứng với $1+1$. Sang trái một hàng là thêm một, với mẩu giấy cũng như với tổng. Khi đặt tính nhân, các hàng cộng lại với nhau, giống như các mẩu giấy. Trò này dùng được khi trong bảng không có số nào lớn hơn $9$. Gặp số lớn hơn thì cho mỗi mấu hai chữ số.

## Câu đố

1. Oliver muốn làm lệch hai con xúc xắc sao cho mỗi tổng từ $2$ đến $12$ đều có xác suất $\frac1{11}$. Mỗi con được có sáu xác suất riêng. Vì sao cậu không bao giờ làm được? (Hãy xét các tổng $2$, $12$ và $7$.)
2. Biến đếm $X$ có móc áo $G(s)$. Móc áo của $2X$ và của $X+3$ là gì?
3. Thay $s=-1$ vào một móc áo. Những thẻ nào mang dấu trừ? Hãy dùng điều đó để tìm xác suất số ô là số chẵn, với bảng $0{,}2$; $0{,}4$; $0{,}1$; $0{,}3$, và xác suất để khi tung $100$ đồng xu cân đối, số mặt ngửa là số chẵn.
4. Một con xúc xắc thường quyết định sẽ tung mấy đồng xu. Móc áo của số mặt ngửa là gì? Xác suất không có mặt ngửa nào là bao nhiêu?
5. Trong một gia đình, mỗi người không có con với xác suất $0{,}1$, có một con với xác suất $0{,}9$, và không ai có hai con. Dòng họ có chắc chắn tắt không? Xác suất để mười trang sau trang đầu vẫn còn người mang họ là bao nhiêu?
6. Một phân phối có $M(t)=\frac12e^{-t}+\frac14+\frac14e^{2t}$. Phân phối này nhận những giá trị nào, với xác suất nào? Kỳ vọng và phương sai là bao nhiêu?
7. Sai số của một chiếc cân có $M(t)=e^{2t^2}$. Đó là phân phối nào? Cộng bốn sai số độc lập như thế thì tổng có phân phối nào?
8. Tối nay chỉ có $20$ lá thư. Hãy lấy $s=3$ và tìm một chặn trên cho xác suất có từ $15$ lần "có lẽ có" trở lên, rồi so với lời hứa của chương 4. Vì sao xác suất này lớn hơn hẳn trường hợp $75$ trong $100$, dù cả hai lần đều là ba phần tư?

::: {.answers}
**Lời giải.**

1. Gọi $a$ và $b$ là xác suất ra $1$ của hai con, $c$ và $d$ là xác suất ra $6$. Tổng $2$ và tổng $12$ đòi hỏi $ab=\frac1{11}$ và $cd=\frac1{11}$. Trong tổng $7$ có hai cặp $1+6$ và $6+1$, với xác suất $ad$ và $cb$. Tích của hai số này là $ab\cdot cd=\frac1{121}$, mà hai số dương có tích như thế thì tổng ít nhất là $\frac2{11}$. Vậy tổng $7$ có xác suất ít nhất gấp đôi mức cậu muốn.
2. Giá trị $2k$ treo ở mấu có $s^{2k}$, nên $2X$ có móc áo $G(s^2)$. Với $X+3$, mọi thẻ dời sang phải ba mấu, nên móc áo là $s^3G(s)$.
3. Các mấu lẻ mang dấu trừ. Vậy $G(-1)$ là xác suất "chẵn" trừ xác suất "lẻ". Cộng cả hai thì được $1$, nên xác suất "chẵn" là $\frac{1+G(-1)}2$. Với những chiếc ô, $G(-1)=0{,}2-0{,}4+0{,}1-0{,}3=-0{,}4$, suy ra $0{,}3$, đúng bằng $0{,}2+0{,}1$. Với các đồng xu, $G(-1)=\left(\frac{1-1}2\right)^{100}=0$, nên xác suất đúng bằng $\frac12$.
4. Với $k$ đồng xu, móc áo là $\left(\frac{1+s}2\right)^k$, và mỗi $k$ từ $1$ đến $6$ có xác suất $\frac16$. Đó là móc áo của con xúc xắc với $\frac{1+s}2$ thay vào chỗ $s$, tức là hàm lồng trong hàm như ở truyện 9.3. Tại $s=0$, giá trị là $\frac16\left(\frac12+\frac14+\dots+\frac1{64}\right)=\frac16\cdot\frac{63}{64}\approx0{,}16$.
5. Chắc chắn tắt. Mỗi trang của gia đình này có một người hoặc không có ai. Xác suất vẫn còn người sau mười trang là $0{,}9^{10}\approx0{,}35$, sau năm mươi trang là khoảng $0{,}005$, và cứ thế tiến về $0$. Kỳ vọng $0{,}9$ nhỏ hơn $1$, nên điều này khớp với truyện 9.3.
6. Số mũ cho biết các giá trị: $-1$ với xác suất $\frac12$, $0$ với $\frac14$, $2$ với $\frac14$. Kỳ vọng là $-\frac12+\frac24=0$. Kỳ vọng của bình phương là $\frac12+\frac44=1{,}5$, và đó cũng là phương sai, vì kỳ vọng bằng $0$.
7. Phân phối chuẩn có kỳ vọng $0$ và phương sai $1$ có hàm sinh mômen $e^{t^2/2}$. Mọi giá trị lớn gấp đôi thì $t$ thành $2t$, và ta được $e^{4t^2/2}=e^{2t^2}$. Vậy sai số có phân phối chuẩn với phương sai $4$. Bốn thừa số cho $e^{8t^2}=e^{16t^2/2}$, tức là phân phối chuẩn với phương sai $16$, độ lệch chuẩn $4$.
8. $\frac{2^{20}}{3^{15}}\approx0{,}073$. Lời hứa cho $\frac5{25}=0{,}2$, còn xác suất đúng khoảng $0{,}021$. Trong chặn trên này, mỗi lá thư góp thừa số $0{,}877$. Hai mươi thừa số như thế cho $0{,}073$, một trăm thừa số cho $0{,}0000021$.

*Con xúc xắc bốn mặt.* Có, nếu con ấy nhận cả hai tấm $1+s$. Khi đó con kia có chín mặt. Có ba cặp như vậy: $1,2,2,3$ với $1,3,3,5,5,5,7,7,9$; rồi $1,2,4,5$ với $1,2,3,3,4,5,5,6,7$; và $1,4,4,7$ với $1,2,2,3,3,3,4,4,5$.

*Tất cả các cặp.* Có chín cặp: ba cặp trên, hai cặp có $2$ và $18$ mặt, hai cặp có $3$ và $12$ mặt, hai cặp có $6$ và $6$ mặt. Những con nhỏ là $1,2$ và $1,4$, rồi $1,2,3$ và $1,3,5$. Hai cặp sáu mặt là cặp thường và cặp trong cánh cửa tủ. (Nếu cho phép cả con chỉ có một mặt ghi số $1$ thì có thêm cặp thứ mười.)

*Gia đình có một phần ba.* Xác suất không có con và xác suất có hai con là $0{,}05$ và $0{,}15$; $0{,}1$ và $0{,}3$; $0{,}15$ và $0{,}45$; $0{,}2$ và $0{,}6$; $0{,}25$ và $0{,}75$. Lần nào số sau cũng gấp ba số trước. Với mọi bảng có nhiều nhất hai con, xác suất dòng họ tắt là xác suất không có con chia cho xác suất có hai con. Nếu thương ấy không nhỏ hơn $1$, hoặc nếu không ai có thể có hai con, thì dòng họ chắc chắn tắt. Xác suất có một con không ảnh hưởng gì, miễn là nhỏ hơn $1$: có một con thì câu hỏi chỉ được chuyển nguyên sang trang sau.

*Chiếc máy tính.* $11^5=161\,051$, vì trong các số của năm đồng xu có hai số $10$, mà một chỗ không chứa nổi số $10$. Các số đúng nằm trong $101^5=10\,510\,100\,501$: $1,5,10,10,5,1$. Cốc giấu kín là $12252:12=1021$, vậy trong cốc có $4$, $2$, $2$ và $1$.
:::

## Sổ tay của cả chương

Gần nửa đêm, bác thợ làm bánh hắng giọng. Một nhóm bìa của bác là con xúc xắc bốn mặt, nhóm kia là con chín mặt. Oliver bảo xúc xắc thì phải có sáu mặt. Bác bảo ở tiệm bánh người ta đếm theo lát. Bác cắt ổ bánh thành chín lát đều nhau, lấy nụ đinh hương viết số lên từng lát rồi bỏ vào giỏ. Còn bốn mặt kia thì bác dùng bốn cái bánh mì tròn.

Rồi bác chuyển mấy tấm bìa, và mỗi con có sáu mặt. Bác chuyển thêm một tấm nữa và đọc to: $1,2,2,3,3,4$. Oliver buông tay xuống, và trên tấm biển sau lưng cậu cũng ghi đúng những số ấy.

Trong lúc đó Alice đã chép cả chương vào một trang giấy:

| Truyện | Câu hỏi | Viết ra điều gì | Việc gì thành dễ | Cẩn thận |
|---|---|---|---|---|
| Móc áo | Cả một bảng thì treo vào đâu? | $G(s)=p_0+p_1s+p_2s^2+\dots$ | Độ dốc tại $1$ là kỳ vọng | Chỉ dùng cho các giá trị $0,1,2,\dots$ |
| Mặt đồng hồ | Mỗi tổng hay ra đến mức nào? | $G_X(s)\cdot G_Y(s)$ | Muốn có tổng, chỉ việc nhân | Các số hạng phải độc lập |
| Gia phả | Dòng họ có tắt không? | $q=G(q)$ | Nghiệm đầu tiên kể từ $0$ là xác suất cần tìm | Kỳ vọng lớn hơn $1$ vẫn chưa chắc còn mãi |
| Cái chuông | Giá trị không đi theo nấc thì sao? | $M(t)=\mathbb E[e^{tX}]$ | Các độ dốc tại $0$ là kỳ vọng của các lũy thừa | Hàm có thể vô hạn |
| Xúc xắc lạ | Cùng đường cong thì có cùng phân phối không? | $M_X=M_Y$ trên một đoạn quanh $0$ | Nhận ra phân phối của tổng | Tổng không xác định được các số hạng |
| Hộp mực | Lệch xa đến thế thì hiếm đến đâu? | $\dfrac{G(s)}{s^a}$ | Ước lượng phần ở xa mà khỏi cộng | Chặn trên chỉ nói "nhiều nhất" |

Dưới bảng, cô ghi điểm chung của cả sáu truyện. Trước hết, gói mọi xác suất vào một hàm số mà không mất gì. Sau đó, một việc dài với cái bảng thành một việc ngắn với hàm số: tổng thành tích, kỳ vọng thành độ dốc.

::: {.verse}
**Chín lát bánh**

| Bánh mì chín lát bằng nhau,
| Đinh hương chấm số, một màu nâu non.
| Thêm vào bốn ổ tròn tròn,
| Rút đôi cộng lại, vẫn còn tổng xưa.
| Số ba đâu mất, lạ chưa?
| Còn vài mẩu vụn, bác vừa uống trà.
| Bác cười: "Chớ trách bác mà,
| Làm con xúc xắc cũng là bánh thôi."
:::

## Cánh cửa tiếp theo

Quá nửa đêm họ mới khóa cửa kho. Đường về nhà phải qua sông, và ở bến phà có ông Arthur. Ông ở tầng trên quán trà bên quảng trường Đồng Hồ, ra khỏi nhà là để đồng xu chọn đường. Đêm nay chiếc phà do ông lái. Một tay ông cầm đèn, tay kia tung đồng xu.

Mặt ngửa là đi ngược dòng, mặt sấp là đi xuôi dòng. Oliver đếm, vì cậu không nhịn được. Sau mười lần tung có bảy mặt ngửa, tỉ lệ là $0{,}7$. Sau hai mươi lần có mười một, tỉ lệ là $0{,}55$.

"Ông định tung đến bao giờ ạ?" Alice hỏi.

"Đồng xu chưa nói gì đến chuyện dừng cả," ông Arthur đáp.

![Hình 6. Ông Arthur ở bến phà, với ngọn đèn và đồng xu.](figs/06-vi.svg)

Alice nghĩ đến chiếc móc áo trên thanh treo rèm. Với mười lần tung, một trăm lần hay một nghìn lần, chiếc móc áo ấy cho biết số mặt ngửa đi xa được tới đâu. Nhưng đêm nay thì không có lần tung cuối cùng. Nếu cứ tung mãi không dừng, chuyện gì sẽ xảy ra với trung bình?
