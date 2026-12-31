---
title: Hai chồng đã xếp thứ tự
form: 2
quote: "Tớ có một nghìn chồng, và chồng nào cũng xếp đúng thứ tự tuyệt đối."
by: "Oliver, ngồi dưới sàn văn phòng cảng, lúc hai giờ mười lăm phút chiều"
---

Cái hộp đựng phiếu neo thuyền chỉ yếu có một chỗ, và chỗ đó là đáy hộp. Mỗi tờ phiếu ghi số hiệu của một chiếc thuyền, cả thảy có một nghìn tờ. Giờ thì chúng nằm khắp sàn văn phòng cảng, mặt chữ ngửa lên, theo đúng thứ tự lúc rơi xuống, còn bác hoa tiêu thì muốn chúng trở lại theo thứ tự số hiệu.

"Như cầm bài trên tay ấy mà," Oliver bảo. "Rút từng lá, rồi cài vào đúng chỗ."

Hầu như ai cũng làm thế, và làm thế chẳng có gì sai. Nhưng chương này hỏi: làm thế thì tốn bao nhiêu? Mỗi lần so hai tờ phiếu với nhau, bác hoa tiêu tính là một lần nhìn. Một giây bác so được bốn cặp, nên cứ biết số lần nhìn là biết số giây.

## Từng tờ một

Oliver lấy tám tờ đầu tiên xếp thành một dãy: 37, 80, 14, 58, 3, 94, 25, 42. Phần bên trái của dãy đã đúng thứ tự, và lúc đầu phần ấy chỉ có mỗi tờ 37. Tờ kế tiếp được đem so với tờ ngay bên trái. Nếu tờ bên trái lớn hơn, hai tờ đổi chỗ cho nhau, rồi lại so với tờ bên trái tiếp theo. Gặp một tờ nhỏ hơn, hoặc không còn tờ nào nữa, là đã đến đúng chỗ.

| Tờ phiếu | Gặp những tờ | Lần nhìn | Đổi chỗ | Phần đã đúng thứ tự |
|---|---|---:|---:|---|
| 80 | 37 | 1 | 0 | 37 80 |
| 14 | 80, 37 | 2 | 2 | 14 37 80 |
| 58 | 80, 37 | 2 | 1 | 14 37 58 80 |
| 3 | 80, 58, 37, 14 | 4 | 4 | 3 14 37 58 80 |
| 94 | 80 | 1 | 0 | 3 14 37 58 80 94 |
| 25 | 94, 80, 58, 37, 14 | 5 | 4 | 3 14 25 37 58 80 94 |
| 42 | 94, 80, 58, 37 | 4 | 3 | 3 14 25 37 42 58 80 94 |

Mười chín lần nhìn, mười bốn lần đổi chỗ. Cách làm này gọi là **sắp xếp chèn**. Nó đúng, vì xong mỗi tờ thì phần bên trái lại đúng thứ tự và dài thêm một tờ. Xong tờ cuối cùng thì phần bên trái chính là cả dãy.

![Hình 1. Dãy phiếu trước mỗi tờ mới. Phần tô màu đã đúng thứ tự, mũi tên chỉ chỗ mà tờ tiếp theo sẽ đến.](figs/01-vi.svg)

## Mười bốn cặp ngược

Alice viết dãy số lúc mới rơi xuống, bên dưới viết dãy đã đúng thứ tự, rồi nối những số bằng nhau lại. Xong cô bé đếm những chỗ hai đường cắt nhau. Có mười bốn chỗ, đúng bằng số lần đổi chỗ.

![Hình 2. Mỗi chỗ cắt là một cặp đứng ngược thứ tự. Có mười bốn cặp.](figs/02-vi.svg)

Hai đường cắt nhau khi số lớn đứng bên trái số nhỏ, chẳng hạn 80 và 14. Một cặp như thế gọi là một **nghịch thế**. Mỗi lần đổi chỗ là đổi hai tờ cạnh nhau đang đứng ngược, và mọi cặp khác giữ nguyên trước sau như cũ. Vậy mỗi lần đổi chỗ xóa đúng một nghịch thế. Cuối cùng không còn nghịch thế nào, cho nên số lần đổi chỗ bằng số nghịch thế, với bất cứ dãy nào từng rơi xuống sàn.

Trước mỗi lần đổi chỗ phải có một lần nhìn. Ngoài ra, mỗi tờ mới tốn thêm nhiều nhất một lần nhìn nữa, là lần nhìn thấy một tờ nhỏ hơn. Với tám tờ thì nhiều nhất là thêm bảy lần, ở đây là năm.

Bây giờ đến một nghìn tờ. Chúng tạo thành bao nhiêu cặp? Tờ nào cũng đi với 999 tờ khác, và nếu mỗi cặp chỉ đếm một lần thì có $\frac{1000\cdot999}2=499\,500$ cặp. Nếu các tờ rơi xuống theo thứ tự ngược hoàn toàn thì cặp nào cũng là nghịch thế, và bác hoa tiêu phải so suốt 34 giờ 41 phút.

Một dãy rơi bừa thì không đến nỗi ấy. Nhưng tệ đến mức nào? Hãy lấy một dãy rồi đọc từ cuối lên đầu. Cặp nào đang ngược thì thành xuôi, cặp nào đang xuôi thì thành ngược. Thế là một dãy và dãy đọc ngược của nó chia nhau tất cả các cặp, trung bình mỗi bên một nửa. Nếu mọi thứ tự đều có khả năng như nhau thì trung bình có 249 750 nghịch thế, tức là hơn 17 giờ của bác hoa tiêu. Số phiếu gấp đôi thì số cặp gấp khoảng bốn lần. Đó là $\Theta(n^2)$, chiếc thuyền có hình bình phương trên buồm.

Lúc ấy là một giờ mười lăm. Từ giờ đến tối, chẳng ai làm nổi 17 giờ công.

## Hai chồng phiếu

Ở cuối bức tường có hai chồng nhỏ không nằm trong hộp. Hoa tiêu ở bến đông và bến tây vẫn xếp phiếu theo thứ tự, tờ nhỏ nhất để trên cùng. Chồng bến đông có 14, 37, 58, 80, chồng bến tây có 3, 25, 42, 94. Gộp hai chồng đã xếp thứ tự thành một chồng thì tốn bao nhiêu?

Alice nhìn hai tờ trên cùng, 14 và 3. Tờ nhỏ nhất trong cả tám tờ nhất định là một trong hai tờ này, vì ở chồng nào thì những tờ bên dưới cũng lớn hơn tờ trên cùng. Chỉ một lần nhìn là tìm ra tờ 3. Cô bé đặt tờ ấy xuống, và chồng bến tây giờ có tờ 25 trên cùng. Với những tờ còn lại, lý do vừa rồi lại đúng y như trước.

| Lần nhìn | Trên cùng, bến đông | Trên cùng, bến tây | Đặt xuống |
|---:|---:|---:|---:|
| 1 | 14 | 3 | 3 |
| 2 | 14 | 25 | 14 |
| 3 | 37 | 25 | 25 |
| 4 | 37 | 42 | 37 |
| 5 | 58 | 42 | 42 |
| 6 | 58 | 94 | 58 |
| 7 | 80 | 94 | 80 |

Sau lần nhìn thứ bảy thì chồng bến đông đã hết, và tờ 94 được đặt xuống mà khỏi phải nhìn. Mỗi lần nhìn đặt xuống được một tờ, còn tờ cuối cùng thì không có ai để so. Vậy hai chồng có $p$ và $q$ tờ tốn nhiều nhất $p+q-1$ lần nhìn. Cách này gọi là **trộn**, và trong suốt lúc trộn, không ai phải ngó xuống bên dưới tờ trên cùng.

![Hình 3. Đang trộn, sau hai lần nhìn: tờ 3 và tờ 14 đã đặt xuống, bây giờ 37 gặp 25.](figs/03-vi.svg)

::: {.verse}
**Trước cổng**

| Hai hàng chờ trước cổng,
| Thấp trước, cao đứng sau.
| Muốn tìm người thấp nhất,
| Chỉ cần so hai đầu.
|
| Người ấy đi vào trước,
| Hàng ấy bước lên thay.
| Một hàng mà đã hết,
| Hàng kia cứ vào ngay.
:::

"Giá mà một nghìn tờ này nằm sẵn thành hai chồng đúng thứ tự," Alice nói. "Khi ấy nhiều nhất là 999 lần nhìn."

## Oliver làm ra những chồng đúng thứ tự

Thế là Oliver được giao làm hai chồng đúng thứ tự, mỗi chồng 500 tờ. Cậu nghĩ xem làm sao có được một chồng 500 tờ đúng thứ tự, và thấy rằng chỉ cần có hai chồng 250 tờ đúng thứ tự. Muốn có những chồng ấy thì cần những chồng 125 tờ. Cứ thế cậu chia, rồi lại chia, và đến hai giờ mười lăm, một nghìn tờ phiếu nằm riêng từng tờ trên sàn, trên bàn, trên lò sưởi và trên cầu thang. Euclid ngồi lên một tờ mà chưa ai cần đến.

"Xong rồi," Oliver nói. "Tớ có một nghìn chồng, và chồng nào cũng xếp đúng thứ tự tuyệt đối."

![Hình 4. Một nghìn chồng, và không chồng nào sai thứ tự.](figs/04-vi.svg)

Bác hoa tiêu mở miệng định nói rồi lại thôi, vì cậu nói đúng. Chồng chỉ có một tờ thì đúng thứ tự, bởi làm gì có tờ thứ hai để đứng sai chỗ. Mà từ những chồng đúng thứ tự, ta trộn được thành những chồng lớn hơn cũng đúng thứ tự. Chỉ còn việc đi ngược lại con đường cậu vừa đi: hai chồng một tờ thành một chồng hai tờ, hai chồng hai tờ thành một chồng bốn tờ.

Với tám tờ đầu tiên, việc ấy diễn ra như sau.

| Vòng | Các chồng sau vòng ấy | Lần nhìn |
|---|---|---:|
| lúc đầu | 37, 80, 14, 58, 3, 94, 25, 42 | 0 |
| 1 | 37 80, 14 58, 3 94, 25 42 | 4 |
| 2 | 14 37 58 80, 3 25 42 94 | 6 |
| 3 | 3 14 25 37 42 58 80 94 | 7 |

Tổng cộng 17 lần nhìn, còn chèn từng tờ thì mất 19. Với tám tờ thì gần như chẳng bõ công.

![Hình 5. Đi xuống thì chia, đi về thì trộn.](figs/05-vi.svg)

Cách này gọi là **sắp xếp trộn**: chia đôi, xếp thứ tự từng nửa cũng bằng cách ấy, rồi trộn lại. Vì sao nó đúng với mọi số tờ? Một tờ thì đã đúng thứ tự. Còn nếu cách này đúng với mọi chồng nhỏ hơn thì nó cũng đúng với chồng đang xét, vì hai nửa đều nhỏ hơn, và trộn hai chồng đúng thứ tự thì được một chồng đúng thứ tự. Một chuỗi lý do như thế, đi từ trường hợp nhỏ lên mọi trường hợp lớn hơn, gọi là quy nạp.

## Tính sổ

Vậy một nghìn tờ tốn bao nhiêu? Trong mỗi vòng, mỗi tờ được đặt xuống nhiều nhất một lần, và mỗi lần nhìn đặt xuống một tờ. Vậy mỗi vòng tốn chưa đến 1000 lần nhìn, dù có bao nhiêu chồng.

Còn có bao nhiêu vòng? Bằng số lần Oliver đã phải chia. Chồng lớn nhất lần lượt có 1000, 500, 250, 125, 63, 32, 16, 8, 4, 2 và 1 tờ. (Chia 125 tờ thì một nửa có 63, vì không ai cắt đôi một tờ phiếu.) Đó là mười lần chia. Vậy tổng cộng chưa đến $10\cdot1000=10\,000$ lần nhìn, dù phiếu rơi xuống kiểu gì. Bác hoa tiêu cần chưa đến 42 phút.

![Hình 6. Số lần nhìn cho 1000 tờ phiếu.](figs/06-vi.svg)

Nói chung có $\lceil\log_2n\rceil$ vòng, tức là logarit làm tròn lên. Vậy sắp xếp trộn cần nhiều nhất $n\lceil\log_2n\rceil$ lần nhìn, và đó là $O(n\log n)$. Với một triệu tờ thì chênh lệch không còn tính bằng giờ nữa. Sắp xếp trộn cần nhiều nhất 20 triệu lần nhìn, vì $2^{20}$ hơn một triệu một chút. Sắp xếp chèn thì trung bình cần khoảng 250 tỉ.

Nhưng sắp xếp chèn cũng có lúc hơn. Nếu các tờ đã đúng thứ tự sẵn thì mỗi tờ mới chỉ cần một lần nhìn, cả thảy 999, và không tờ nào phải đổi chỗ. Dãy có ít nghịch thế thì tốn ít. Khi có một chiếc thuyền mới vào cảng và chỉ phải cài thêm một tờ vào nghìn tờ đã xếp, chẳng ai đi bày ra một nghìn chồng.

## Mười nét bút chì

Họ bắt đầu lúc hai giờ rưỡi. Những vòng đầu làm trên bàn, những vòng sau làm dưới sàn, và đến bốn giờ kém mười lăm thì phiếu đã nằm trong hộp, còn dưới đáy hộp có lót một tấm ván.

Alice mở lại ngăn kéo dưới cùng, lấy ra cuốn sổ thứ hai, cuốn ghi theo thứ tự số hiệu. Mặt trong bìa sổ, chỗ chưa ai để ý, có mười nét bút chì. Vậy là ngày trước đã có người ngồi đây suốt một buổi chiều, cứ xong một vòng lại gạch một nét.

## Con đường đã đi

![Hình 7. Từ cái hộp vỡ đáy đến một chồng duy nhất.](figs/07-vi.svg)

::: {.verse}
**Mười nét**

| Tám tờ xếp tám chồng riêng,
| Vòng đầu gộp lại, còn liền bốn thôi.
| Vòng hai thành bốn một đôi,
| Vòng ba còn một, thế rồi là xong.
| Gấp đôi số giấy, số vòng
| Chỉ tăng có một, mà không tăng nhiều.
| Nghìn tờ gộp một buổi chiều,
| Mười vòng, mười nét gạch đều bên nhau.
:::

Có thể làm với số lần nhìn ít hơn nữa không? Câu hỏi ấy phải đợi đến truyện cuối của chương này. Oliver thì có câu hỏi khác. Chia đôi có ích đến thế, nên bây giờ việc gì cậu cũng muốn chia, từ sơn thuyền đến gọt khoai. Có phải cứ chia đôi là đỡ công?

## Bí mật toán học

> **Sắp xếp** là đưa $n$ thứ về đúng thứ tự. Ta đếm số lần so.
>
> **Sắp xếp chèn** đưa từng thứ một vào đúng chỗ. Số lần đổi chỗ bằng số **nghịch thế**, tức là số cặp đứng ngược thứ tự. Có nhiều nhất $\dfrac{n(n-1)}2$ nghịch thế, và trung bình là một nửa số ấy nếu mọi thứ tự có khả năng như nhau. Thời gian là $\Theta(n^2)$, cả trong trường hợp xấu nhất lẫn tính trung bình.
>
> **Trộn:** hai dãy đúng thứ tự có $p$ và $q$ thứ gộp thành một với nhiều nhất $p+q-1$ lần so.
>
> **Sắp xếp trộn** chia đôi, xếp thứ tự từng nửa cũng bằng cách ấy, rồi trộn lại. Cách này cần nhiều nhất
> $$n\lceil\log_2n\rceil$$
> lần so, nên thời gian là $O(n\log n)$.

Cách đọc các ký hiệu: $\lceil x\rceil$ là $x$ làm tròn lên thành số nguyên, nên $\lceil\log_2 1000\rceil=10$. Số trên là một cái nắp, chưa phải số chính xác. Một chương trình cộng số lần nhìn lớn nhất của từng lần trộn cho kết quả 8977 với một nghìn tờ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sắp xếp chèn | Cài một lá bài vào tay bài | Cho dãy ngắn và dãy gần đúng thứ tự |
| Nghịch thế | Hai đường cắt nhau | Đếm xem một thứ tự sai đến đâu |
| Trộn | Hai người đứng đầu hàng trước cổng | Gộp hai dãy mà khỏi ngó xuống dưới |
| Sắp xếp trộn | Một nghìn chồng một tờ | Xếp thứ tự những dãy dài |
| Số vòng | Mười nét bút chì | Dãy dài gấp đôi thì thêm một vòng |

## Thử nghĩ xem

1. Dãy 3, 1, 2, 5, 4 có bao nhiêu nghịch thế? Sắp xếp chèn cần bao nhiêu lần nhìn?
2. Hãy trộn 1, 4, 9 với 2, 3, 10, 12. Cần bao nhiêu lần nhìn, và những tờ nào được đặt xuống mà không phải nhìn?
3. Hai chồng đúng thứ tự, mỗi chồng 500 tờ. Có thể trộn xong với ít nhất bao nhiêu lần nhìn?

::: {.answers}
**Lời giải.** 1. Ba: 3 đứng trước 1, 3 đứng trước 2, và 5 đứng trước 4. Các tờ 1, 2, 5, 4 cần 1, 2, 1 và 2 lần nhìn, cộng lại là 6. 2. Năm lần nhìn: 1, 2, 3, 4 và 9 được đặt xuống. Khi ấy chồng thứ nhất đã hết, 10 và 12 theo sau mà không phải nhìn. 3. 500. Nếu tờ nào của chồng này cũng nhỏ hơn mọi tờ của chồng kia thì sau 500 lần nhìn, chồng này hết. Nhìn ít hơn thì chưa đặt xuống đủ 500 tờ, nên chưa chồng nào hết.
:::

## Ghi chú lịch sử

**Cách sắp xếp kèm một cái nháy mắt.** Nhiều danh sách trong máy tính đã gần đúng thứ tự từ trước khi có ai sắp xếp. Trong mã nguồn của ngôn ngữ Python có một bài viết của Tim Peters về cách tận dụng điều đó. Máy đi qua danh sách một lần, tìm những đoạn đã đúng thứ tự sẵn, đoạn nào ngắn quá thì chèn thêm cho dài, rồi trộn các đoạn lại. Danh sách $N$ thứ mà đã đúng thứ tự từ đầu thì chỉ cần $N-1$ lần so. Ông gọi đó là một cách sắp xếp trộn tự nhiên, ổn định, biết thích nghi, và đặt cho nó một cái tên khiêm tốn: "timsort (hey, I earned it <wink>)", nghĩa là "sắp xếp kiểu Tim (này, tôi xứng đáng được thế mà, nháy mắt)".

*Nguồn: T. Peters, listsort.txt, trong thư mục Objects của mã nguồn CPython.*
