---
title: Ba mẩu giấy trong nắp vali
form: 2
---

Phép thử nhanh hơn đã nằm ngay trước mũi ông Bernard suốt bốn mươi năm. Trong nắp vali có một cái túi nhỏ để đựng cà vạt. Ông Bernard không có cà vạt nên chưa bao giờ ngó vào. Alice thì ngó, và cô tìm thấy ba mẩu giấy, nét mực đã phai, của một người thủ thư đời trước. Mẩu nào cũng hứa sẽ cho biết một thế giới có xếp được vào vali hay không, và không mẩu nào nhắc đến ông khách mang những tấm thảm chưa ai từng thấy.

| Mẩu giấy | Việc phải làm | Thế giới đỗ nếu |
|---|---|---|
| Đám đông | Mời vô số khách vào thế giới | Lần nào họ cũng chen chúc quanh một điểm nào đó |
| Thảm đánh số | Chỉ nhận những bộ thảm có tấm số 1, tấm số 2, cứ thế tiếp | Lần nào vài tấm trong số ấy cũng đủ |
| Con mọt sách | Cho một con mọt cắn hết chỗ này đến chỗ khác, mỗi con số một miếng | Lần nào cũng có một số miếng cắn, theo đúng thứ tự, đi tới một nơi nào đó |

Mẩu nào cũng có chữ "lần nào cũng", nên gặp may một lần thì chưa xong. Có ba chữ cần hiểu cho đúng. Đám đông **chen chúc quanh** điểm $p$ nếu trong mỗi tập mở phủ lên $p$ đều có một vị khách khác chính $p$. Các miếng cắn **đi tới** $p$ nếu trải tấm thảm nào lên $p$ thì kể từ một miếng nào đó trở đi, tất cả đều nằm dưới tấm ấy. Còn trong một dãy miếng cắn, ta được bỏ bớt bao nhiêu miếng tùy thích, miễn là vẫn còn lại vô số miếng và thứ tự giữ nguyên.

![Hình 1. Ba mẩu giấy trong nắp vali: một đám đông, những tấm thảm đánh số và một con mọt sách.](figs/01-vi.svg)

## Mời mọt ăn tối

Alice thử mẩu thứ ba trước, vì con mọt đang ở sẵn đấy. Cô đặt chú ta lên một sợi dây dài một mét có đủ hai đầu. Con mọt hỏi dây có tẩm hồ không, rồi bắt đầu. Cắn chỗ này, cắn chỗ kia, quay lại cắn sát bên miếng đầu tiên. Chú ta không theo kế hoạch nào, và cũng không dừng. Có chắc là một số miếng cắn phải đi tới đâu đó không?

Hãy tưởng tượng ta cắt đôi sợi dây. Vô số miếng cắn không thể vắng mặt ở cả hai nửa, vậy ít nhất một nửa có vô số miếng. Giữ lại nửa ấy rồi lại chia đôi. Lại có một nửa mang vô số miếng cắn.

| Số lần chia đôi | Độ dài đoạn được giữ | Số miếng cắn trong đoạn |
|---:|---:|---|
| 0 | 100 cm | vô số |
| 1 | 50 cm | vô số |
| 3 | 12,5 cm | vô số |
| 7 | khoảng 8 mm | vô số |
| 10 | khoảng 1 mm | vô số |

Các đoạn nằm lồng vào nhau, đoạn nào cũng có đủ hai đầu. Trong một thế giới compact, những đoạn đóng lồng nhau như thế có chung một điểm $p$. Bây giờ lấy một miếng cắn ở đoạn đầu, một miếng muộn hơn ở đoạn thứ hai, một miếng muộn hơn nữa ở đoạn thứ ba, cứ thế mãi. Sau mười lần chia đôi, các miếng ấy cách $p$ không quá một mi-li-mét, sau hai mươi lần thì không quá một phần nghìn mi-li-mét. Chúng đi tới $p$. Con mọt muốn ngang bướng đến đâu cũng được, trên sợi dây này thế nào cũng có một điểm mà chú ta cứ phải quay về gần mãi.

![Hình 2. Chia đôi sợi dây và giữ lại nửa có vô số miếng cắn. Các đoạn khép dần vào một điểm.](figs/02-vi.svg)

Trên sợi dây đã mất hai đầu thì con mọt thoát được. Chú ta cắn ở $\frac12$, ở $\frac13$, ở $\frac14$, cứ thế tiếp. Những miếng cắn này không đi tới đâu cả, vì nơi duy nhất để tới đã bị cắt mất rồi. Trên đường thẳng vô tận còn dễ hơn, chỉ cần cắn ở $1$, $2$, $3$ rồi đi mãi. Vậy với cả ba vị khách quen của chúng ta, mẩu giấy thứ ba trả lời giống hệt các tấm thảm.

::: {.verse}
**Phép ăn uống của mọt**

| Chỗ này gặm một miếng con,
| Chỗ kia một miếng, vẫn còn thòm thèm.
| Ăn trưa rồi lại ăn đêm,
| Chẳng cần sổ sách, chẳng thêm luật gì.
| Thế mà dây có hai bề,
| Đi đâu rồi cũng quay về chốn xưa.
| Hỏi rằng đã chán hay chưa,
| Vẫn nghe lạo xạo như mưa quanh nhà.
:::

"Thế thì đốt hết thảm đi!" Oliver nói, vì phần lớn thảm là do cậu vác. Giáo sư Abel lấy bao diêm khỏi tay cậu. Một phép thử đúng ba lần thì mới chỉ được thử ba lần. Ở Topolia còn có những thế giới không có thước đo, và phải đem mấy mẩu giấy ra thử ở đó nữa.

## Giày trong hộp

Thế giới đầu tiên như vậy nằm ngay ngoài hành lang. Đó là một dãy hộp giày đánh số $1,2,3$, cứ thế không dứt, mỗi hộp có một chiếc giày trái và một chiếc giày phải. Tập mở của thế giới này gồm toàn những hộp nguyên vẹn: ai lấy một chiếc là lấy luôn chiếc kia.

Bây giờ một đám đông giày tụ lại. Trong đám ít nhất có một chiếc, chẳng hạn chiếc trái của hộp 5. Hãy nhìn sang chiếc phải của hộp 5. Mỗi tập mở phủ lên chiếc này đều chứa cả hộp, nên cũng chứa chiếc trái. Thế là có một vị khách khác chính điểm ấy, mà mẩu giấy thứ nhất chỉ đòi có vậy. Vậy đám giày có chen chúc quanh một điểm, dù trong hộp chỉ có hai chiếc và ngoài kia là một dãy hộp dài vô tận. Mẩu thứ nhất nói được.

Mẩu thứ hai nói không. Lấy tấm thảm số 1 là hộp 1, tấm số 2 là hộp 2, cứ thế tiếp. Tất cả hợp lại phủ kín đám giày, và không tấm nào được về nhà. **Phép thử đám đông yếu hơn phép thử thảm đánh số.**

![Hình 3. Dãy hộp giày. Tấm thảm nào phủ chiếc phải trong hộp 5 thì cũng phủ luôn chiếc trái.](figs/03-vi.svg)

## Cái kệ không bản danh sách nào kê hết

Sau chuyện ấy, người ta vẫn còn tin ít nhất hai mẩu kia. Nhưng dưới hầm thư viện có một cái kệ dài hơn ta tưởng. Sách xếp thành một hàng, giữa các cuốn là bụi, nên tất cả làm thành một đường liền không đứt. Trước mỗi cuốn sách chỉ có chừng ấy cuốn, đủ ít để đánh số hết bằng $1,2,3$, cứ thế mãi. Vậy mà cả cái kệ thì dài đến nỗi không bản danh sách nào kiểu ấy kê được hết sách, và kệ không có cuốn cuối cùng. Có một cái kệ như thế là một định lý về những thứ tự rất dài, và ở đây tôi đành bỏ qua cách dựng.

Thả con mọt vào đó. Mỗi con số chú ta cắn một miếng. Trước mỗi miếng cắn chỉ có số sách vừa một bản danh sách, và gộp tất cả những bản danh sách ấy lại thì vẫn vừa một bản. Vậy chúng chưa dùng hết cái kệ, và có một cuốn sách $b$ đứng sau mọi miếng cắn. Cả đời con mọt trôi qua ở phía trước cuốn $b$. Tính đến $b$ thì cái kệ giống như một sợi dây đủ hai đầu, điều này tôi cũng phải nhờ bạn tin. Do đó một số miếng cắn đi tới đâu đó. Mẩu thứ ba nói được, và mẩu thứ hai cũng nói được.

Còn thảm thì sao? Có vị khách mang đến, cho mỗi chỗ trên kệ, tấm thảm "tất cả những gì đứng trước chỗ này". Chỗ nào cũng đứng trước một chỗ khác, nên mọi thứ được phủ kín. Giờ hãy giữ lại vài tấm. Tấm dài nhất hết ở một chỗ nào đó, và từ chỗ ấy trở đi kệ để trống. Cái kệ không vào vali được. Con mọt chỉ có mỗi con số một miếng cắn, đời quá ngắn để nhận ra điều này.

![Hình 4. Mọi miếng cắn của con mọt nằm trước một cuốn sách b. Nhưng vài tấm thảm bất kỳ vẫn để trống phần còn lại của cái kệ dài.](figs/04-vi.svg)

| Thế giới | Đám đông | Thảm đánh số | Con mọt | Mọi bộ thảm: compact? |
|---|---|---|---|---|
| Dây đủ hai đầu | được | được | được | có |
| Dây mất hai đầu | không | không | không | không |
| Dãy hộp giày | được | không | không | không |
| Cái kệ dài | được | được | được | không |

Thế là một dãy hộp giày và một cái kệ đã làm ba mẩu giấy mất hết tiếng thơm.

## Từ cái nào suy ra cái nào

Tuy vậy mấy mẩu giấy không phải vô dụng. Có câu trả lời này thì đôi khi được luôn câu trả lời kia. Nếu bộ thảm nào cũng chỉ cần vài tấm thì bộ thảm đánh số cũng vậy, nên mọi thế giới compact đều qua được mẩu thứ hai. Lát nữa ta sẽ thấy thế giới nào qua được phép thử con mọt thì cũng qua được mẩu thứ hai. Và ai qua mẩu thứ hai thì qua mẩu thứ nhất. Lý do nói gọn là thế này: nếu có một đám đông chẳng chen chúc quanh đâu cả, hãy lấy từ đó các vị khách số 1, 2, 3 và cứ thế tiếp, rồi cho tấm thảm số $n$ là cả thế giới bỏ đi các vị khách từ số $n$ trở đi. Những tấm thảm này phủ kín tất cả, còn vài tấm thì không bao giờ đủ.

Giờ đến con mọt. Giả sử một bộ thảm có các tấm số 1, 2, 3 và cứ thế tiếp, mà không vài tấm nào là đủ. Khi đó con mọt có thể cắn miếng đầu ở một chỗ tấm 1 để hở, miếng thứ hai ở một chỗ mà tấm 1 và tấm 2 đều để hở, và miếng thứ $n$ ở một chỗ mà $n$ tấm đầu đều để hở. Nếu thế giới này qua được mẩu thứ ba thì một số miếng cắn đi tới một điểm $p$. Điểm $p$ nằm dưới một tấm thảm nào đó, chẳng hạn tấm số 40. Vậy kể từ một miếng nào đó trở đi, mọi miếng được chọn đều nằm dưới tấm 40. Nhưng từ miếng số 40 trở đi, miếng nào cũng được cắn ở chỗ tấm 40 không phủ tới. Điều ấy không thể xảy ra, vậy hóa ra vài tấm đã là đủ.

![Hình 5. Từ cái nào suy ra cái nào. Không mũi tên nào đi từ các mẩu giấy trở lại những tấm thảm, còn con mọt và những tấm thảm thì không quyết định thay nhau.](figs/05-vi.svg)

Ngay cả một thế giới compact cũng có khi không qua được phép thử con mọt. Ví dụ quen thuộc là một tích có vô số thừa số, và nói cho hết thì tối nay không đủ. Vì thế trong hình không có mũi tên từ những tấm thảm sang con mọt.

## Hễ có thước đo

Bấy giờ Alice đặt cây thước của Oliver lên bàn, và cuộc cãi cọ chấm dứt. **Trong một thế giới có khoảng cách, cả bốn phép thử cho cùng một câu trả lời.** Vậy trên đường thẳng, trong mặt phẳng và trong mọi thế giới đo được, chỉ cần con mọt là đủ. Lý do gồm hai bước, và ở cả hai bước con mọt đều ra làm chứng.

Bước một: khách mang bộ thảm nào đến cũng có một cỡ đồng xu sao cho đặt đồng xu cỡ ấy ở đâu thì cả đồng xu cũng nằm gọn dưới một tấm thảm. Giả sử cỡ nhỏ mấy cũng không được. Khi đó với mỗi $n$ có một đồng xu cỡ $\frac1n$ không nằm gọn dưới tấm nào, và con mọt cắn vào giữa từng đồng. Một số miếng cắn đi tới một điểm $p$. Có một tấm thảm phủ lên $p$, và quanh $p$ tấm ấy còn chút khoảng trống. Một đồng xu tí xíu ở sát $p$ lọt vào khoảng trống này, trong khi ta vừa bảo đồng ấy không lọt vào đâu cả.

Bước hai: vài đồng xu cỡ ấy phủ kín thế giới. Đặt một đồng, rồi đồng thứ hai sao cho tâm nằm ở chỗ chưa được phủ, rồi đồng thứ ba, cứ thế tiếp. Nếu việc này không bao giờ hết thì các tâm cách nhau ít nhất một bán kính đồng xu, và những miếng cắn ở các chỗ như vậy chẳng thể đi tới đâu. Trên sợi dây một mét của ta, với những đồng xu vươn ra mỗi bên 5 cm, chậm nhất là sau 21 đồng thì xong. Mỗi đồng xu nằm gọn dưới một tấm thảm. Cứ mỗi đồng lấy một tấm như thế, và vài tấm thảm phủ kín thế giới.

![Hình 6. Những đồng xu cùng một cỡ phủ kín sợi dây. Đồng nào cũng nằm gọn dưới một tấm thảm, nên vài tấm là đủ.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ mấy mẩu giấy trong nắp vali đến những đồng xu trên sợi dây.](figs/07-vi.svg)

Không có thước thì thảm nói lời cuối cùng. Có thước thì con mọt biết chẳng kém gì thảm, mà mời mọt lại dễ hơn nhiều.

::: {.verse}
**Ba mẩu giấy đáng giá bao nhiêu**

| Mẩu đầu chỉ ngó đám đông,
| Mẩu hai bắt thảm lưng còng đeo tên,
| Mẩu ba mời mọt ăn đêm,
| Mẩu nào cũng có khi nên việc mình.
| Đến nơi thước đã tàng hình,
| Cả ba có lúc thình lình nói sai.
| Thảm kia xin giữ lâu dài,
| Thước đâu đem tới thì ai cũng mừng.
:::

Ông Bernard cất ba mẩu giấy vào túi, rồi viết thêm bên dưới cho bốn mươi năm sau: "Chỉ khi có thước." Đoạn ông nhìn vào danh sách của mình. Về đường thẳng vô tận, cả ba mẩu giấy đều nhất trí với những tấm thảm: phải ở ngoài. Nhưng trên đó có người ở, và họ cũng muốn đi du lịch. Cư dân của một đường thẳng vô tận thì tính sao đây?

## Bí mật toán học

> **Ba người họ hàng.** Một không gian là **compact theo điểm giới hạn** nếu mỗi tập con vô hạn có điểm giới hạn, là **compact đếm được** nếu mỗi phủ mở gồm các tập $U_1,U_2,U_3,\dots$ có một phủ con hữu hạn, và là **compact theo dãy** nếu mỗi dãy có một dãy con hội tụ.
>
> **Suy ra được gì.** Không gian compact thì compact đếm được. Không gian compact theo dãy thì compact đếm được. Không gian compact đếm được thì compact theo điểm giới hạn. Nói chung không mũi tên nào đảo chiều được.
>
> **Khi có thước.** Trong không gian metric, cả bốn điều là một.

Điểm giới hạn của một tập là điểm $p$ mà mỗi tập mở phủ lên $p$ đều chứa một điểm của tập ấy khác $p$. Dãy con là những gì còn lại khi ta bỏ bớt các miếng cắn. Cái kệ dài có tên là tia dài, còn nếu chỉ tính sách thì là không gian $[0,\omega_1)$.

## Sổ tay của Alice

| Ý | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Compact theo điểm giới hạn | Đám đông thế nào cũng phải chen chúc ở đâu đó | Phép thử đầu tiên, còn yếu |
| Compact đếm được | Những tấm thảm đánh số | Nhịp cầu nối các phép thử kia |
| Compact theo dãy | Con mọt trên sợi dây đủ hai đầu | Tìm lời giải như giới hạn của những lần thử ngày càng khá hơn |
| Hộp giày | Chiếc giày kia lúc nào cũng ở đó | Thấy rằng phép thử đám đông quá dễ dãi |
| Kệ dài | Con mọt không tới được cuối | Thấy rằng các số $1,2,3,\dots$ có khi còn quá ít |
| Không gian metric | Những đồng xu cùng một cỡ | Phép thử nào dễ thì dùng phép ấy |

## Thử nghĩ xem

1. Trên sợi dây $[0,1]$, con mọt lần lượt cắn ở $\frac12$, $\frac12$, $\frac13$, $\frac23$, $\frac14$, $\frac34$, cứ thế tiếp. Một số miếng cắn có thể đi tới đâu?
2. Một con phố vô tận có những ngôi nhà đánh số $1,2,3$, cứ thế mãi, và tập nhà nào cũng mở. Ba mẩu giấy nói gì?
3. Một thế giới chỉ có năm điểm. Vì sao thế giới ấy qua được phép thử con mọt, dù các tập mở có là gì đi nữa?

::: {.answers}
**Lời giải.** 1. Tới $0$ và tới $1$. Cứ hai miếng thì một miếng đi về phía $0$, miếng kia đi về phía $1$. Tất cả các miếng gộp lại thì không đi tới đâu, nhưng mẩu giấy không đòi điều đó. 2. Cả ba đều nói không. Tập chỉ gồm ngôi nhà $p$ là một tấm thảm phủ lên $p$ mà không có vị khách nào khác, nên chẳng ai chen chúc ở đâu. Mỗi nhà một tấm thảm thì hỏng mẩu thứ hai. Các miếng cắn ở $1,2,3$, cứ thế mãi làm hỏng mẩu thứ ba. 3. Con mọt cắn vô số lần mà chỉ có năm chỗ. Vậy có một chỗ bị cắn đi cắn lại mãi, và những miếng cắn ấy đi tới chính chỗ đó.
:::

## Ghi chú lịch sử

**Hai người bơi.** Khái niệm không gian compact theo nghĩa những tấm thảm là của Pavel Aleksandrov và Pavel Urysohn. Hai ông bắt đầu cùng nhau nghiên cứu tô pô ở gần Moskva vào mùa hè năm 1922. Trước đó có thời gian Aleksandrov đã bỏ toán để đi làm người dàn dựng kịch. Năm 1924 hai ông đến thăm Hausdorff ở Bonn. Ngày nào họ cũng bơi ngang sông Rhine, một việc chẳng an toàn chút nào và khiến Hausdorff không bằng lòng. Tháng tám, họ đi nghỉ ở một làng chài vùng Bretagne. Sáng ngày 17 tháng 8, Urysohn bắt đầu viết một bài báo mới, rồi cũng trong ngày hôm ấy ông chết đuối ở Đại Tây Dương. Trong hai năm tiếp theo, Aleksandrov dành một phần thời gian để chuẩn bị cho công trình của bạn mình được xuất bản.

*Nguồn: J J O'Connor và E F Robertson, "Pavel Sergeevich Aleksandrov", MacTutor History of Mathematics Archive.*
