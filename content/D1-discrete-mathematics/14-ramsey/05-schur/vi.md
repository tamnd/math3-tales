---
title: Một đĩa cộng một đĩa khác
form: 2
quote: "Ăn một đĩa là lịch sự. Ăn hai đĩa là làm toán."
by: "Bà bếp, nói vọng qua ô cửa bếp"
---

Trong nhà này, chiếc đĩa số 7 đựng đúng bảy thìa súp, và cả bàn không ai thấy thế là lạ.

Bà chủ nhà có những chiếc đĩa đánh số 1, 2, 3 và cứ thế tiếp tục, đĩa mang số nào thì đựng bấy nhiêu thìa. Đến thứ Năm tuần thứ năm, bà muốn sơn lại viền đĩa, chiếc đỏ, chiếc xanh. Bà chỉ dặn một điều. Bà đã thấy chuyện gì xảy ra khi các đĩa 1, 3 và 4 có viền giống nhau. Một người để ý rằng hai đĩa đầu cộng lại vừa bằng đĩa thứ ba, một người khác nói to điều ấy lên, thế là cả bàn làm toán cho đến lúc tráng miệng. Còn nếu các viền khác nhau thì chẳng ai để ý gì.

Vậy người sơn phải tránh **bẫy cộng**: ba đĩa $a$, $b$ và $a+b$ có viền cùng một màu. Khách cũng có thể xin thêm một lần nữa vào chính chiếc đĩa của mình. Khi ấy đĩa 1 được dùng hai lần và đựng bằng đĩa 2, nên $1+1=2$ cũng là một cái bẫy, nếu hai viền ấy giống nhau. Nói chung, $a=b$ là được phép.

![Hình 1. Hai cái bẫy cộng. Ở cái bẫy bên dưới, cùng một chiếc đĩa được dùng hai lần.](figs/01-vi.svg)

Có thể sơn được bao nhiêu đĩa, kể từ đĩa 1, mà không mắc bẫy? Oliver cầm lấy cây cọ. Cậu tin chắc rằng còn sơn thì còn sơn tiếp được, miễn là nghĩ kỹ trước mỗi nét cọ.

## Hai màu

Oliver sơn đĩa 1 màu đỏ. Sơn xanh cũng thế thôi, vì chỉ có tên màu thay đổi. Từ đó trở đi, cậu không còn được chọn nữa.

| Đĩa | Viền | Vì sao |
|---:|---|---|
| 1 | đỏ | đĩa đầu tiên thì tùy ý |
| 2 | xanh | $1+1=2$, mà đĩa 1 đỏ |
| 4 | đỏ | $2+2=4$, mà đĩa 2 xanh |
| 3 | xanh | $1+3=4$, mà đĩa 1 và đĩa 4 đỏ |
| 5 | không màu nào | $1+4=5$ với hai đĩa đỏ, $2+3=5$ với hai đĩa xanh |

Với bốn đĩa thì cách này được, và ngoài việc đổi hai màu cho nhau thì không còn cách nào khác. Đến đĩa 5 là hết đường. Có năm đĩa và hai màu thì thế nào cũng mắc một cái bẫy cộng.

![Hình 2. Bốn viền đầu tiên ép buộc lẫn nhau. Đến đĩa 5 thì không còn màu nào. Viền đỏ vẽ bằng vòng liền, viền xanh vẽ bằng vòng đứt.](figs/02-vi.svg)

::: {.verse}
**Lời than của người sơn đĩa**

| Đĩa một tô màu đỏ,
| Đĩa hai phải tô xanh.
| Hai với hai thành bốn,
| Bốn đỏ, chớ loanh quanh.
|
| Một với ba thành bốn,
| Nên ba xanh cho xong.
| Còn năm? Đỏ cũng hỏng,
| Xanh cũng hỏng, đi tong!
:::

## Màu thứ ba

Thế là phải mở thêm hộp sơn thứ ba, màu tím, mà ta vẽ bằng vòng chấm. Có thêm màu để chọn, Oliver đi được xa hơn. Sau cả một buổi tối, cậu đã sơn được mười ba đĩa.

| Viền | Các đĩa | Vì sao không có bẫy |
|---|---|---|
| đỏ | 1, 4, 10, 13 | các tổng không quá 13 là 2, 5, 8, 11, không số nào ở đây |
| xanh | 2, 3, 11, 12 | các tổng không quá 13 là 4, 5, 6, 13, không số nào ở đây |
| tím | 5, 6, 7, 8, 9 | tổng nhỏ nhất là $5+5=10$ |

Đĩa 14 thì chẳng màu nào nhận. Đỏ đã có $1+13$, xanh có $2+12$, tím có $5+9$. Nhưng đây mới là một cách sơn. Biết đâu có cách khéo hơn đi được đến đĩa 100? Và biết đâu có mười màu thì sơn mãi cũng được?

![Hình 3. Mười ba đĩa với ba màu. Mỗi đường cong nối hai đĩa cùng màu mà cộng lại đựng 14 thìa, nên đĩa 14 không vào màu nào được.](figs/03-vi.svg)

Đến đây ta không thể thử hết mọi cách sơn được nữa, nhất là với mọi số màu. Phải có một lý lẽ, và lý lẽ ấy đang treo ngoài sảnh.

## Dãy móc treo áo

Ngoài sảnh có một dãy móc treo áo rất dài, đánh số 1, 2, 3 và cứ thế tiếp tục. Ba vị khách đứng dưới móc chờ lấy áo: nhà thực vật học ở móc 2, ông nha sĩ ở móc 6 và bà thợ khắc ở móc 9. Alice nhìn các khoảng cách. Từ 2 đến 6 là 4 móc, từ 6 đến 9 là 3 móc, còn từ 2 đến 9 là 7 móc. Mà $4+3=7$. Ba vị khách nào đứng thành dãy cũng thế: hai khoảng cách đầu cộng lại bằng khoảng cách thứ ba.

Khoảng cách nào cũng là một số nguyên dương, tức là số của một chiếc đĩa. Bây giờ ta để cho đĩa tô màu các vị khách. Giữa hai vị khách bất kỳ ta vẽ một nét, và nét ấy mang màu của chiếc đĩa có số bằng khoảng cách giữa họ.

![Hình 4. Ba vị khách đứng dưới móc của mình. Các khoảng cách là 4, 3 và 7, và các nét mang màu của những đĩa này trong Hình 3: đỏ, xanh và tím.](figs/04-vi.svg)

Vậy bộ ba cùng màu lúc này nghĩa là gì? Nghĩa là có ba vị khách mà ba nét giữa họ cùng một màu. Vậy ba chiếc đĩa ứng với ba khoảng cách ấy cùng một màu, mà trong ba số này hai số cộng lại bằng số thứ ba. Đó chính là một cái bẫy cộng. Nếu hai khoảng cách ngắn bằng nhau thì đó là bẫy của người xin thêm, và vì lẽ ấy ngay từ đầu ta đã phải cho phép $a=b$.

Mà bộ ba cùng màu thì ta đã biết khi nào buộc phải có. Với hai màu, sáu vị khách là đủ. Họ treo áo lên các móc từ 1 đến 6. Khoảng cách giữa họ là từ 1 đến 5, nên ta cần các đĩa từ 1 đến 5. Truyện đầu tìm ra một bộ ba giữa các vị khách, và bộ ba ấy là một cái bẫy cộng trong năm chiếc đĩa. Đúng như điều Oliver đã thấy khi cầm cọ.

![Hình 5. Oliver thử sơn đĩa 5 màu đỏ. Sáu vị khách ở các móc từ 1 đến 6 chỉ cho cậu thấy cái bẫy: bộ ba ở các móc 1, 2 và 6 có khoảng cách 1, 4 và 5.](figs/05-vi.svg)

Với ba màu, 17 vị khách là đủ, như ta đã biết từ thứ Năm tuần thứ ba. Họ đứng ở các móc từ 1 đến 17, và khoảng cách giữa họ là từ 1 đến 16. Vậy 16 chiếc đĩa với ba màu thì luôn có một cái bẫy cộng, và có khéo mấy cũng không bao giờ sơn được đến đĩa 100. Với số màu nào cũng có một số khách như thế, nên với số màu nào cũng có lúc phải dừng. Có mười màu thì đi được xa hơn, nhưng không đi mãi được. Đó là **định lý Schur**.

Bạn để ý xem chuyện gì vừa xảy ra. Các con số không có bạn bè, và chẳng ai hỏi chúng về sơ đồ nào cả. Thế mà một câu nói về khách ăn tối lại cho ta một câu nói về phép cộng.

## Điều các vị khách không biết

Với hai màu, các vị khách trả lời là 5, và đó đúng là con số thật. Với ba màu, họ trả lời là 16. Con số ấy có đúng hẳn không? Không. Một chương trình nhỏ đã xét hết những cách sơn không mắc bẫy. Với 13 đĩa thì có những cách như vậy, với 14 đĩa thì không còn cách nào. Ở đây các vị khách cẩn thận quá mức, vì những sơ đồ lấy từ đĩa ra là loại sơ đồ đặc biệt. Nét giữa móc 1 và móc 3 buộc phải cùng màu với nét giữa móc 5 và móc 7.

| Số màu | Số khách buộc phải có bộ ba | Vậy chắc chắn có bẫy khi có | Thật ra chắc chắn có bẫy từ |
|---:|---:|---:|---|
| 1 | 3 | 2 đĩa | 2 đĩa |
| 2 | 6 | 5 đĩa | 5 đĩa |
| 3 | 17 | 16 đĩa | 14 đĩa |
| 4 | 66 | 65 đĩa | 45 đĩa (ta tạm tin) |

Con số 45 được tìm ra bằng máy tính vào những năm 1960. Với năm màu, con số là 161, và mãi đến năm 2017 người ta mới biết. Ghi chú lịch sử sẽ kể chuyện ấy.

Oliver đặt cây cọ xuống. Bà chủ nhà quyết định rằng món súp nào thì mười ba chiếc đĩa cũng đủ.

## Con đường đã đi

![Hình 6. Từ những chiếc đĩa ra dãy móc áo, rồi trở lại.](figs/06-vi.svg)

Sơn đã khô mà Oliver vẫn còn ấm ức. Trước là khách khứa, mời kiểu gì cũng rơi vào một trật tự nào đó, bây giờ đến cả đĩa cũng thế. Cậu tuyên bố thứ Năm tới sẽ tự tay làm ra một sự lộn xộn hoàn hảo: một hàng nến đỏ và xanh mà không ai tìm được trong đó chút gì đều đặn. Nếu hàng nến thật dài, liệu có làm được không? Đó là câu chuyện cuối cùng về bà chủ nhà.

## Bí mật toán học

> **Định nghĩa.** Một tập các số nguyên dương gọi là **không chứa tổng** nếu nó không bao giờ chứa đồng thời $a$, $b$ và $a+b$. Ở đây $a=b$ là được phép.
>
> **Định lý (Schur).** Cho $r$ màu, và giả sử $N+1$ vị khách là đủ để buộc phải có một bộ ba cùng màu với $r$ màu. Nếu tô các số $1,\dots,N$ bằng $r$ màu thì trong đó có $a$, $b$ và $a+b$ cùng một màu.
>
> **Chứng minh.** Lấy các điểm $1,\dots,N+1$ và cho cạnh nối $i$ với $j$ mang màu của số $|i-j|$, một số nằm từ 1 đến $N$. Khi ấy có một bộ ba cùng màu $i<j<k$. Đặt $a=j-i$ và $b=k-j$. Thế thì $a+b=k-i$, và ba số này cùng một màu.
>
> **Các giá trị.** Số $N$ lớn nhất không mắc bẫy là 1, 4 và 13 khi có một, hai và ba màu.

Cách đọc các ký hiệu: $|i-j|$ là khoảng cách giữa móc $i$ và móc $j$, tức là số lớn trừ số nhỏ. Nói cách khác, định lý bảo rằng không thể chia các số $1,\dots,N$ thành $r$ tập không chứa tổng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bẫy cộng | Các đĩa 1, 3 và 4 có viền giống nhau | Nói rõ phải tránh điều gì |
| Xin thêm một lần | Đĩa 1 dùng hai lần | Không quên trường hợp $a=b$ |
| Lựa chọn bị ép buộc | Bốn viền đầu tiên | Xét hết mọi cách sơn chỉ với vài bước |
| Khoảng cách | Khách đứng dưới móc treo áo | Biến cách tô màu các số thành sơ đồ của khách |
| Định lý Schur | Bộ ba của khách là cái bẫy của đĩa | Chứng tỏ có bao nhiêu màu thì cũng phải dừng |

## Thử nghĩ xem

1. Bà chủ nhà sơn đỏ mọi đĩa mang số lẻ. Có thể có bẫy cộng màu đỏ không, dù bà có bao nhiêu đĩa?
2. Bà có các đĩa từ 1 đến 10 và muốn sơn tím càng nhiều đĩa càng tốt mà không mắc bẫy màu tím. Vì sao chọn 6, 7, 8, 9 và 10 thì được? Thêm đĩa 5 vào thì hỏng ở đâu?
3. Ba vị khách đứng ở các móc 3, 8 và 13. Các nét giữa họ ứng với những đĩa nào, và nếu cả ba nét đều đỏ thì đó là loại bẫy gì?

::: {.answers}
**Lời giải.** 1. Không. Tổng của hai số lẻ là số chẵn, mà không đĩa số chẵn nào có viền đỏ. 2. Tổng nhỏ nhất của hai số trong đó là $6+6=12$, lớn hơn 10. Thêm đĩa 5 thì có $5+5=10$, cái bẫy của người xin thêm. 3. Các khoảng cách là 5, 5 và 10. Nếu cả ba nét đều đỏ thì đĩa 5 và đĩa 10 đều đỏ. Đó là cái bẫy $5+5=10$.
:::

## Ghi chú lịch sử

**Những cuốn sách của Issai Schur.** Issai Schur chứng minh định lý này để làm công cụ cho một câu hỏi về lũy thừa và số dư. Ông là giáo sư nổi tiếng ở Berlin. Năm 1935, chính quyền Đức Quốc xã tước ghế giáo sư của ông, vì ông là người Do Thái. Năm 1939, ông rời nước Đức sang Palestine, và để có tiền sống ở đó, ông phải bán những cuốn sách toán yêu quý cho một viện nghiên cứu ở Princeton. Ông mất ở Tel Aviv ngày 10 tháng 1 năm 1941, đúng ngày sinh nhật thứ 66.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Issai Schur", MacTutor History of Mathematics.*

**Một chứng minh nặng hai petabyte.** Với năm màu, năm 2017 Marijn Heule cho thấy rằng 160 số thì còn tô được mà không mắc bẫy, còn 161 số thì không. Nếu chỉ dùng một bộ xử lý, phép tính ấy phải chạy hơn 14 năm. Máy tính còn ghi lại cả chứng minh của mình, và bản ghi này dài hơn hai petabyte, tức là hai triệu gigabyte. Một chương trình thứ hai, mà chính chương trình ấy cũng đã được chứng minh là đúng, đọc lại toàn bộ bản ghi. Việc đọc lại tốn hơn 36 năm tính theo thời gian của một bộ xử lý.

*Nguồn: M. J. H. Heule, "Schur Number Five", arXiv:1711.08076, 2017.*
