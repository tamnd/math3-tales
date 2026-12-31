---
title: Ngọn hải đăng quay về
form: 2
quote: "Tôi không sợ bóng tối. Tôi chỉ thích đứng trong ánh đèn mà nhìn ra thôi."
by: "Juno, bồ câu số 10, theo cách hiểu của ông Gurrisk"
---

Đáng lẽ sáu giờ chiều thứ Hai ấy Juno đã phải về nhà, và ông Gurrisk ra cửa sổ ngóng nhiều đến nỗi mũi ông để lại trên kính một vết tròn.

Ban ngày Juno là một cô bồ câu can đảm. Đêm xuống thì đang ở đâu Juno đậu luôn ở đấy, và chỉ chịu bay dọc theo luồng sáng của ngọn hải đăng, khi luồng sáng chỉ về phía nhà bồ câu và soi rõ suốt đường về. Đèn không cần chiếu trúng cửa. Lệch không quá năm độ thì Juno vẫn thấy mái nhà.

Khổ nỗi ngọn hải đăng đang hỏng. Đáng lẽ giữa hai lần lóe sáng, đèn quay đúng một vòng, và cứ mỗi phút lại lóe thẳng vào nhà bồ câu. Nhưng người ta đã lắp nhầm một bánh xe. Một sợi dây vòng qua bánh xe ấy và qua cái trống nhỏ có gắn đèn. *Đường kính* của bánh xe lại dài đúng bằng *chu vi* của cái trống. Mà chu vi bánh xe thì gấp $\pi$ lần đường kính của nó. Vì thế khi bánh xe quay một vòng, hết một phút, nó kéo cái trống quay $\pi$ vòng. Tức là $3{,}14159\ldots$ vòng.

Ba vòng trọn thì không đáng kể, vì đèn quay đủ ba vòng lại nhìn về hướng cũ. Phần còn lại là $0{,}14159\ldots$ vòng. Cả vòng có 360 độ, vậy phần ấy là $50{,}973$ độ. Từ lần lóe này sang lần lóe sau, luồng sáng nhảy thêm một góc như thế.

![Hình 1. Đường kính bánh xe bằng chu vi cái trống. Bánh xe quay một vòng thì trống quay 3,14 vòng.](figs/01-vi.svg)

Lần lóe số 0 còn chiếu đúng nhà bồ câu. "Thế bao giờ đèn quay lại chỗ này?" ông Gurrisk hỏi.

Đúng hẳn chỗ này thì không bao giờ. Số $\pi$ là **số vô tỉ**, nghĩa là không phải phân số của hai số nguyên. Điều này ở đây ta đành tin, vì muốn chứng minh phải cần công cụ của một tập khác. Nếu sau một số lần lóe, chẳng hạn 50, đèn đứng đúng chỗ xuất phát, thì 50 lần $\pi$ sẽ là một số vòng nguyên, và $\pi$ sẽ là phân số có mẫu số 50. Vậy luồng sáng không bao giờ trở lại đúng hẳn chỗ cũ. Một bước nhảy kiểu ấy ta sẽ gọi là bước lệch.

## Oliver chạy

Oliver xách đèn lồng đi đón Juno, chạy đến chỗ bờ biển vừa có ánh sáng. Đến nơi thì ánh sáng đã ở chỗ khác.

::: {.verse}
**Oliver đuổi theo ánh đèn**

| Đèn lóe sáng đằng kia,
| Cậu chạy ào lại đó.
| Đến nơi, đèn đã tắt,
| Sáng lại tận đằng nọ.
|
| Bảy lần đèn lóe sáng,
| Một vòng đảo chạy xong.
| Về gần nơi xuất phát,
| Mồ hôi chảy ròng ròng.
:::

Lúc ấy là lần lóe số 7. Cậu mệt đến mức tưởng mình chưa hề nhúc nhích. Cô bé Alice thì ngồi lại trên bậc đá với cái la bàn, ghi xem luồng sáng chỉ về đâu, tính bằng độ kể từ hướng nhà bồ câu, luôn theo chiều quay của đèn. Mỗi số bằng số đứng trước cộng thêm $50{,}973$, và khi vượt quá 360 thì bớt đi một vòng.

| Lần lóe số | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Số độ | 0 | 51,0 | 101,9 | 152,9 | 203,9 | 254,9 | 305,8 | 356,8 | 47,8 | 98,8 |

Ở lần số 7, luồng sáng chỉ $356{,}8$ độ, chỉ còn thiếu $3{,}2$ độ là đến nhà bồ câu. Đó là may mắn, hay bước lệch nào sớm muộn cũng làm được như thế?

## Cắt vòng tròn

Vòng tròn không có góc nào để cái kéo bắt đầu. Nhưng có thể cắt như cắt bánh. Alice vẽ vòng tròn ra, chia thành chín miếng, mỗi miếng 40 độ, và quy ước vạch mở đầu miếng nào thì thuộc về miếng ấy. Mười lần lóe, từ số 0 đến số 9, rơi vào chín miếng. Vậy có hai lần rơi vào cùng một miếng, và hai hướng ấy cách nhau chưa đến 40 độ.

![Hình 2. Mười lần lóe trên vòng tròn, và chín miếng 40 độ. Có hai miếng chứa hai lần lóe.](figs/02-vi.svg)

Trên hình của cô, đó là lần số 1 và số 8, ở $51{,}0$ và $47{,}8$ độ, rồi cả số 2 và số 9. Nhưng thế vẫn chưa giúp gì cho Juno. Hai lần lóe ấy ở gần *nhau*, còn Juno thì cần một lần lóe ở gần nhà bồ câu.

Nhưng từ điều này ta suy ra được điều kia. Từ lần số 1 đến lần số 8, đèn nhảy bảy bước, và nhảy xong thì đứng lùi lại $3{,}2$ độ so với chỗ ban đầu. Đèn là một cỗ máy, đâu biết mình đang đứng ở chỗ nào. Xuất phát từ đâu thì bảy bước cũng cho kết quả như nhau: lùi $3{,}2$ độ. Vậy hãy cho đèn bắt đầu từ nhà bồ câu, ở lần số 0. Bảy bước sau, ở lần số 7, đèn còn thiếu $3{,}2$ độ là đến nhà bồ câu. Một phép trừ đã đổi "gần nhau" thành "gần chỗ xuất phát": $8-1=7$.

![Hình 3. Vẫn bảy bước ấy, đi từ hai chỗ. Từ lần 1 đến lần 8, và từ lần 0 đến lần 7, luồng sáng đều lùi 3,2 độ. Vòng cung xám là đường đi của bảy bước, đã bỏ các vòng trọn.](figs/03-vi.svg)

Lập luận này đúng cho mọi góc, vì chín miếng là quá ít cho mười lần lóe, dù đèn có làm gì đi nữa. Vậy đèn nào kiểu này cũng trở về cách chỗ xuất phát chưa đến 40 độ, sau nhiều nhất chín phút.

Thế 40 độ còn xa quá thì sao? Thì cắt nhỏ hơn. Juno cần 5 độ, mà $360/5$ là 72. Lấy 72 miếng và 73 lần lóe, từ số 0 đến số 72. Có hai lần rơi vào cùng một miếng, và số bước giữa hai lần ấy nhiều nhất là 72. Vậy ngay tối thứ Hai, chẳng cần biết góc lệch, ông Gurrisk đã có thể tin chắc rằng trong vòng 72 phút Juno sẽ thấy đường về. Với ngọn đèn này thì chỉ mất bảy phút. Juno bay vào qua cửa sổ, ăn vụn bánh từ túi bên phải, và đòi được công nhận là đúng giờ.

## Tốt hơn chín miếng một chút

Chín miếng là Alice tự chọn. Bỏ đi cũng chẳng sao. Chính mười hướng của đèn đã cắt vòng tròn thành mười khoảng, và các khoảng cộng lại được 360 độ. Theo quy tắc hôm thứ Bảy, có một khoảng không vượt quá mức trung bình, tức là $36$ độ. Hai lần lóe ở hai đầu khoảng ấy là đôi mà ta cần.

Vậy với nhiều nhất chín bước, đèn về cách chỗ xuất phát không quá một phần mười vòng. Cũng như thế, với nhiều nhất $n$ bước, đèn về cách chỗ xuất phát không quá $\frac1{n+1}$ vòng, vì các lần lóe từ số 0 đến số $n$ tạo ra $n+1$ khoảng. Có thể hứa hơn nữa không? Không thể, nếu hứa cho mọi ngọn đèn. Đèn nào nhảy mỗi bước đúng 36 độ thì trong chín lần lóe đầu tiên sau lúc xuất phát, lần nào cũng còn cách chỗ cũ ít nhất 36 độ.

![Hình 4. Vòng tròn được trải thẳng ra. Mười lần lóe tạo thành mười khoảng, trung bình mỗi khoảng 36 độ.](figs/04-vi.svg)

## Ngọn đèn biết gì về phân số

"Bảy bước là 22 vòng," Oliver bảo. Mỗi bước có ba vòng trọn, bảy bước là 21 vòng. Phần còn lại của mỗi bước là $0{,}14159\ldots$ vòng, và bảy phần ấy gộp lại được gần một vòng nữa, đúng cái vòng quanh đảo mà cậu đã chạy. Vậy cậu nói gần đúng. Bảy bước là $7\pi\approx21{,}99115$ vòng, còn $22$ vòng thì dài hơn thế $0{,}00885$ vòng, vẫn là $3{,}2$ độ khi nãy. Nếu $7\pi$ gần bằng 22 thì $\pi$ gần bằng $22/7$. Từ $7\pi$ và 22 sang $\pi$ và $22/7$, ta đã chia cho 7, nên sai số cũng được chia cho 7:

$$\frac{22}{7}-\pi=0{,}00126\ldots$$

Với một phân số có mẫu số 7 thì như thế có tốt không? Trên trục số, các phân số có mẫu số 7 đứng cách nhau từng quãng $1/7$. Vậy lấy số nào thì phân số gần nhất cũng cách số ấy nhiều nhất nửa quãng, tức là $1/14$, chừng $0{,}071$. Chỉ biết mẫu số là 7 thì ta hứa được đến thế thôi. Phân số $22/7$ còn gần hơn thế, gấp trên năm mươi lần.

![Hình 5. Trục số ở gần số 3. Các phân số có mẫu số 7 đứng xa nhau, và một phân số ở rất gần số pi. Bên dưới là chỗ ấy được phóng to.](figs/05-vi.svg)

Ngọn đèn cho biết vì sao có những mẫu số tốt đến vậy. Hãy tạm quên các số chính xác, và chỉ dùng điều mà mười lần lóe đã hứa: trong chín bước đầu, có một bước đưa đèn về cách chỗ xuất phát không quá $\frac1{10}$ vòng. Ở đây là bước 7. Vậy $7\pi$ lệch khỏi một số nguyên, là 22, nhiều nhất $\frac1{10}$. Chia cho 7, ta thấy $\pi$ lệch khỏi $22/7$ nhiều nhất $\frac1{70}$. Số này nhỏ hơn $\frac1{49}$, tức là $1/7^2$.

Nói bằng chữ thì cũng thế. Ta lấy các lần lóe từ số 0 đến số $n$, và có một bước $q$ nào đó, không vượt quá $n$, đưa đèn về cách chỗ xuất phát không quá $\frac1{n+1}$ vòng. Vậy $q\pi$ lệch khỏi một số nguyên $p$ nhiều nhất $\frac1{n+1}$. Chia cho $q$, ta thấy $\pi$ lệch khỏi $p/q$ nhiều nhất $\frac1{q(n+1)}$. Vì $n+1$ lớn hơn $q$ nên số này nhỏ hơn $1/q^2$.

| Phân số | Mẫu số $q$ | Mẫu số $q$ nào cũng cho được, $1/(2q)$ | Ngọn đèn hứa cho mẫu $q$ của nó, $1/q^2$ | Sai số thật |
|---|---|---|---|---|
| 3/1 | 1 | 0,5 | 1 | 0,1416 |
| 9/3 | 3 | 0,1667 | 0,1111 | 0,1416 |
| 22/7 | 7 | 0,0714 | 0,0204 | 0,0013 |
| 333/106 | 106 | 0,0047 | 0,000089 | 0,000083 |
| 355/113 | 113 | 0,0044 | 0,000078 | 0,0000003 |

Ở hàng đầu, lời hứa chẳng giúp được gì, vì $1$ lớn hơn $0{,}5$. Với mẫu số 2 thì hai bên bằng nhau, và từ 3 trở đi lời hứa tốt hơn. Nhưng không phải *mẫu số nào* cũng giữ được lời hứa. Phân số gần nhất có mẫu số 3 là $9/3$, lệch khỏi $\pi$ đến $0{,}1416$, nhiều hơn $1/9$. Chỉ một số mẫu số giữ được, và ngọn đèn tìm ra chúng. Hai hàng cuối do máy tính ra. Sau 113 phút, đèn chỉ còn cách chỗ xuất phát chừng một phần trăm độ.

## Có bao nhiêu phân số như thế?

Với $\pi$ thì có vô hạn. Giả sử có người đưa ra một danh sách hữu hạn. Không phân số nào trong đó bằng $\pi$, nên phân số nào cũng lệch một chút, và có một độ lệch nhỏ nhất. Bây giờ chọn $n$ lớn đến mức $\frac1{n+1}$ còn nhỏ hơn cả độ lệch ấy. Ngọn đèn cho ta một phân số có sai số không quá $\frac1{q(n+1)}$. Số này không vượt quá $\frac1{n+1}$, nên phân số ấy gần $\pi$ hơn mọi phân số trong danh sách. Vậy danh sách ấy chưa đủ.

Số vô tỉ nào cũng làm được như thế. Với một phân số thì không. Hãy lấy ngọn đèn nhảy mỗi bước $3/8$ vòng. Sau tám bước, đèn đã quay đúng ba vòng và đứng ngay chỗ xuất phát. Vậy chính $3/8$ có sai số bằng 0. Còn những phân số nào khác lệch khỏi $3/8$ chưa đến $1/q^2$?

Hãy thử mẫu số 10. Hiệu giữa $3/8$ và một phân số có mẫu số 10 viết được với mẫu số $8\cdot10=80$, và tử số không bằng 0. Vậy hiệu ấy ít nhất là $\frac1{80}$. Nhưng lời hứa đòi hiệu nhỏ hơn $\frac1{100}$, và điều đó không thể xảy ra. Mẫu số $q$ nào từ 8 trở lên cũng thế: hiệu ít nhất là $\frac1{8q}$, mà số này không nhỏ hơn $\frac1{q^2}$. Chỉ còn các mẫu số từ 1 đến 7, và mỗi mẫu số chỉ có vài phân số ở gần $3/8$. Gộp lại thì chỉ có hữu hạn phân số.

![Hình 6. Ngọn đèn có bước nhảy 3/8 vòng. Đèn dùng tám hướng và về đúng chỗ cũ ở lần lóe số 8.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Con đường của truyện này. Từ một vòng tròn chật chội đến một phân số tốt.](figs/07-vi.svg)

Ông Gurrisk lau sạch ô kính, và Alice lấy ngón tay viết quy tắc lên đó. Hôm nào trời lạnh vẫn còn đọc được.

::: {.verse}
**Bước lệch**

| Bước đi lệch mãi quanh vòng,
| Muốn về đúng chỗ, đừng hòng được đâu.
| Nhưng đi cho đủ dài lâu,
| Phải hai bước nọ gần nhau một lần.
| Đếm xem cách mấy bước chân,
| Đi ngần bước ấy, lại gần chỗ xưa.
:::

Người thợ máy hẹn sáng thứ Ba sẽ đi phà sang sửa. Ngọn đèn có một trật tự mà lúc đầu chẳng ai nhìn ra. Còn ở bến phà, người ta đến sao thì đứng vậy, người cao người thấp, chẳng ai nghĩ gì đến trật tự. Trong một hàng người như thế có trật tự nào không?

## Bí mật toán học

> **Định lý xấp xỉ Dirichlet.** Cho $\alpha$ là một số thực và $n\ge1$ là một số nguyên. Khi đó có các số nguyên $p$ và $q$ với $1\le q\le n$ sao cho
>
> $$\lvert q\alpha-p\rvert\le\frac1{n+1}.$$
>
> **Phân số tốt.** Với $p$ và $q$ ấy,
>
> $$\Bigl\lvert\alpha-\frac pq\Bigr\rvert\le\frac1{q(n+1)}<\frac1{q^2}.$$
>
> **Có bao nhiêu.** Nếu $\alpha$ là số vô tỉ thì có vô hạn phân số $p/q$ có sai số nhỏ hơn $1/q^2$. Nếu $\alpha$ là số hữu tỉ thì chỉ có hữu hạn phân số như thế.

Cách đọc các ký hiệu: $\alpha$ là số vòng đèn quay giữa hai lần lóe, $q$ là số bước nhảy, và $p$ là số vòng nguyên gần nhất. Hai vạch trong $\lvert x\rvert$ chỉ độ lớn của $x$, bỏ dấu đi, nên $\lvert q\alpha-p\rvert$ là khoảng cách từ đèn đến chỗ xuất phát, tính bằng vòng. Số hữu tỉ là số viết được thành phân số của hai số nguyên, như $3/8$. Số vô tỉ là số không viết được như thế.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cắt vòng tròn | Chín miếng bánh, mười lần lóe | Có hai hướng ở gần nhau |
| Lấy hiệu | $8-1=7$ | Biến "gần nhau" thành "gần chỗ xuất phát" |
| Mười khoảng | Vòng tròn trải thẳng | Có một khoảng không quá mức trung bình |
| Cắt nhỏ hơn | 72 miếng cho 5 độ | Muốn gần đến đâu thì chọn đến đó |
| Phân số tốt | 22 vòng trong bảy phút | Đến gần hơn $1/(2q)$ |
| Vô tỉ hay hữu tỉ | Ngọn đèn $3/8$ vòng | Phân biệt hai loại số ấy |

## Thử nghĩ xem

1. Một ngọn đèn quay $\sqrt2=1{,}4142\ldots$ vòng giữa hai lần lóe. Hãy tìm chỗ đứng của đèn ở các lần lóe từ số 0 đến số 5, tính bằng phần của một vòng, lấy hai chữ số sau dấu phẩy. Hai lần nào gần nhau nhất, và chúng cho phân số nào gần $\sqrt2$?
2. Ông Gurrisk muốn đèn về cách chỗ xuất phát không quá một độ. Nếu không biết bước nhảy thì ông phải sẵn sàng chờ bao nhiêu phút?
3. Một ngọn đèn nhảy mỗi bước $2/5$ vòng. Đèn dùng những hướng nào, và khi nào thì về đúng chỗ cũ?

::: {.answers}
**Lời giải.** 1. Các phần là 0; 0,41; 0,83; 0,24; 0,66 và 0,07. Lần số 0 và lần số 5 gần nhau nhất, cách nhau $0{,}07$ vòng. Năm bước chừng 7 vòng, nên phân số là $7/5=1{,}4$. Sai số khoảng $0{,}014$, còn $1/25$ là $0{,}04$. 2. Nhiều nhất 360 phút. Cắt vòng tròn thành 360 miếng một độ. Có 361 lần lóe, từ số 0 đến số 360, không thể mỗi lần một miếng riêng, và giữa hai lần ấy có nhiều nhất 360 bước. (Dùng các khoảng thì chỉ cần 359.) 3. Đèn dùng năm hướng 0, $1/5$, $2/5$, $3/5$ và $4/5$ vòng, theo thứ tự 0, $2/5$, $4/5$, $1/5$, $3/5$. Sau năm bước đèn đã quay đúng hai vòng và về chỗ cũ.
:::

## Ghi chú lịch sử

**Phân số từ một cuốn sách đã mất.** Zu Chongzhi (Tổ Xung Chi), sống ở Trung Quốc từ năm 429 đến năm 501, đưa ra hai phân số cho $\pi$. Ông gọi $22/7$ là giá trị gần đúng và $355/113$ là giá trị chính xác, và ông biết rằng số ấy nằm giữa $3{,}1415926$ và $3{,}1415927$. Tùy thư, bộ sử của nhà Tùy, có chép lại điều này. Cuốn sách trình bày phương pháp của ông đã mất, nên không ai biết ông tìm ra phân số thứ hai bằng cách nào. Phân số ấy nằm ở hàng cuối trong bảng ở trên, và không phân số nào có mẫu số nhỏ hơn mà gần $\pi$ hơn.

*Nguồn: MacTutor History of Mathematics, Đại học St Andrews, "Zu Chongzhi".*
