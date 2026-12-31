---
title: Cuốn album luôn thiếu một con tem
form: 2
quote: "Bộ sưu tập của tôi đủ cả rồi. Chỉ có cuốn album là hơi mỏng."
by: "Bà trưởng bưu điện, trước bữa sáng"
---

Bà trưởng bưu điện không nói "tôi có nhiều tem". Bà nói "tôi có đủ cả", và câu ấy làm Oliver trằn trọc từ tối thứ Hai. Đủ tất cả các số nguyên tố ư? Làm sao người ta biết được một điều như thế?

Sáng thứ Ba, bà giảng cho hai bạn nghe tem dùng để làm gì. Ngày xưa mỗi căn nhà trong vương quốc có một con tem riêng, cho đến hôm cái ngăn kéo đựng tem gãy sập vì nặng. Từ đó người ta chỉ in tem mang số nguyên tố, và lệ là: nhân tất cả các số trên tem của một lá thư với nhau thì được số nhà. Thư gửi nhà số 12 dán các tem 2, 2 và 3. Thư gửi nhà số 35 dán tem 5 và tem 7. Còn bưu điện là nhà số 1, thư của chính bưu điện thì khỏi dán tem.

![Hình 1. Nhân các số trên tem của một lá thư thì được số nhà.](figs/01-vi.svg)

Cách này dùng được cho mọi nhà từ số 2 trở đi, vì số tự nhiên nào từ 2 trở lên cũng là số nguyên tố hoặc tách được thành tích các số nguyên tố (Chương 7). Vậy nếu trong ngăn kéo có đủ mọi số nguyên tố thì gửi thư đến nhà nào cũng được. Cuốn album giữ mỗi loại tem một con, để làm mẫu cho thợ in.

Cô bé Alice xin xem, nhưng bà trưởng bưu điện đặt tay lên bìa. Bà bảo hai bạn mà lật ra thì có khi sẽ thấy thiếu một con. Bà sẽ đặt in con tem ấy rồi dán vào. Đến thứ Tư hai bạn lại thấy thiếu một con khác, rồi thứ Năm lại thế, và rốt cuộc chỉ chứng tỏ rằng bà cẩu thả. Bà muốn biết chuyện khác cơ. Có cuốn album nào đủ được không?

## Một cuốn album nhỏ

Thế là cuốn album vẫn đóng, và hai bạn phải nghĩ về các cuốn album thay vì ngó vào một cuốn. Hãy lấy một cuốn mỏng chỉ có ba con tem 2, 3 và 5. Có nhà nào mà ta không gửi thư đến được bằng ba loại tem ấy, dù mỗi loại được dán bao nhiêu con tùy ý?

Có chứ, nhà số 7. Nhưng số 7 là do nhìn mà thấy. Alice muốn một cách tìm dùng được cho cả album dày. Cô nhân ba con tem với nhau, được 30. Số 30 chia hết cho cả ba. Rồi cô đi thêm một nhà nữa.

| Tem | Chia 30 | Chia 31 thì dư |
|---:|---|---:|
| 2 | vừa hết, được 15 | 1 |
| 3 | vừa hết, được 10 | 1 |
| 5 | vừa hết, được 6 | 1 |

Không thể khác được. Sau 30, bội tiếp theo của 2 là 32, của 3 là 33, của 5 là 35. Nhà số 31 đứng trước cả ba. Đã không chia hết cho con tem nào trong album thì 31 không thể là tích của những con tem ấy, dù ta dán ba con hay ba trăm con.

![Hình 2. Đến 30, cả ba hàng bước chân cùng đặt vào một căn nhà. Sang nhà kế tiếp thì chưa hàng nào tới.](figs/02-vi.svg)

Nhưng thư gửi nhà số 31 vẫn phải có tem, vì số nào từ 2 trở lên cũng là tích của các số nguyên tố. (Bưu điện gọi các số nguyên tố ấy là công thức của con số, giống như công thức nấu ăn: công thức của 12 là 2, 2, 3. Đừng nhầm với công thức trong sách toán.) Vậy album thiếu một số nguyên tố. Ở đây con tem thiếu chính là 31.

## Oliver nhìn thấy một cỗ máy

Oliver còn thấy nhiều hơn thế. Cứ nhân tất cả các số nguyên tố mình có rồi cộng 1 là được một số nguyên tố mới! Thế thì đây là một cỗ máy làm ra số nguyên tố, và cậu cho máy chạy.

| Album | Tích | Cộng 1 | Số nguyên tố? |
|---|---:|---:|---|
| 2, 3 | 6 | 7 | phải |
| 2, 3, 5 | 30 | 31 | phải |
| 2, 3, 5, 7 | 210 | 211 | phải |
| 2, 3, 5, 7, 11 | 2310 | 2311 | phải |

Cậu mất cả một tiếng đồng hồ, vì muốn chắc về 2311 thì phải thử mọi số nguyên tố đến 47. Bốn lần đều phải. Cậu đã tính thuê đóng khung gỗ cho cỗ máy.

Alice xin quay thêm một vòng. Album 2, 3, 5, 7, 11, 13 cho tích 30 030, cộng 1 là 30 031. Sáu con tem trong album thì khỏi thử, vì số nào chia cũng dư 1. Cô thử từ 17, rồi 19, rồi 23, và đến lần thứ mười một thì chia hết: $30\,031=59\cdot509$. Đó không phải số nguyên tố.

![Hình 3. Nhà số 30 031 cần hai con tem, 59 và 509. Cả hai đều không có trong cuốn album sáu trang.](figs/03-vi.svg)

Cỗ máy của Oliver hỏng rồi. Nhưng hãy nhìn hai con tem kia. Cả 59 lẫn 509 đều là số nguyên tố (với 509, ta thử các số nguyên tố đến 19, vì $23\cdot23=529$ đã quá lớn, và lần nào cũng dư), và cả hai đều không có trong album. Chúng không thể có trong album, vì những con tem trong album chia đều dư 1. Vậy lá thư vẫn làm xong việc của mình: dẫn ta đến những số nguyên tố mà album chưa có.

Con tem còn thiếu cũng không nhất thiết lớn hơn những con đã có. Album chỉ có 2 và 7 cho ta $2\cdot7+1=15$, và nhà số 15 cần tem 3 và tem 5. Cả hai đều nằm giữa 2 và 7.

## Lá thư gửi đến căn nhà chưa biết số

Alice lấy một chiếc phong bì và viết, không hề nhìn vào album:

"Kính gửi căn nhà có số bằng tích của tất cả các con tem trong album của bà, cộng thêm 1."

Bà trưởng bưu điện đọc hai lượt. Rồi bà mang album ra sau quầy cho không ai thấy, gọt bút chì và bắt đầu nhân.

Đến trưa thì mặt trước phong bì kín chữ. Bà lật mặt sau. Đến chiều, con số tràn qua mép phong bì, chạy dọc khăn trải bàn, bò sang rèm cửa, leo lên cổ tay áo của bà, và khi con số lên đến tường thì Oliver phải đứng giữ thang. Bà chỉ hé cho biết rằng nhân xong con tem thứ hai mươi lăm thì con số có 37 chữ số, và đó chưa phải con tem cuối.

::: {.verse}
**Địa chỉ trên phong bì**

| Nhân từ sáng đến xế chiều,
|     Phong bì kín chữ, bút liều viết thêm.
| Chữ bò xuống cả chiếc rèm,
|     Lên bàn, lên vách, lem nhem tay bà.
|
| Cuối cùng số một bước ra,
|     Suýt quên, bé tí như là hạt kê.
| Số con con thế mà ghê:
|     Tem trong cuốn ấy đều chê không vừa.
:::

![Hình 4. Album vẫn đóng mà thư vẫn viết được. Địa chỉ nói về cuốn album mà không cần biết bên trong có gì.](figs/04-vi.svg)

Trong khi ấy Alice ngồi uống trà. Cô không cần đến con số. Album có những con tem nào cũng được: tích của chúng chia hết cho từng con. Căn nhà kế tiếp chỉ hơn tích ấy 1 đơn vị, nên chia cho con tem nào cũng dư 1. (Số 1 không phải số nguyên tố, nên với con tem nào thì dư 1 cũng là còn dư thật.) Số nhà ấy ít nhất là 2, nên là tích của các số nguyên tố. Trong các số nguyên tố này, không số nào có trong album.

Bà trưởng bưu điện bảo cả vương quốc làm gì có căn nhà nào như thế. Có lẽ vậy. Nhưng con số thì có, mà câu hỏi là về con số.

Bà nhìn bức tường một lúc lâu. Rồi bà hỏi, nếu bà tìm ra con tem còn thiếu và dán vào thì sao.

Thì lá thư lại dùng được lần nữa. Chữ trên phong bì vẫn thế, "tích của tất cả các con tem trong album của bà, cộng thêm 1", nhưng bây giờ những chữ ấy chỉ đến một căn nhà khác, xa hơn nhiều. Và căn nhà ấy cũng cần một con tem không có trong album. Cứ xem cuốn album mỏng thì rõ. Đầu tiên thiếu 31. Dán 31 vào, căn nhà tiếp theo là $30\cdot31+1=931=7\cdot7\cdot19$, và bây giờ thiếu 7, thiếu cả 19.

![Hình 5. Sau mỗi trang dán thêm, vẫn lá thư ấy lại đòi một con tem nữa.](figs/05-vi.svg)

Điều này đúng cho mọi cuốn album có trang cuối. Trang cuối thì liên quan gì ở đây? Không có trang cuối thì phép nhân không bao giờ xong, và không có tích để mà cộng 1. Vậy lá thư chứng minh được chừng này, không hơn: ai viết ra hữu hạn số nguyên tố, dù ít hay nhiều, thì cũng đã bỏ sót một số. Vì thế người ta nói có **vô hạn** số nguyên tố. Nói thế có nghĩa là không danh sách hữu hạn nào là đầy đủ.

Nhiều người kể chứng minh này theo lối khác: giả sử danh sách đã đủ, rồi đi đến một mâu thuẫn. Như thế cũng được. Nhưng lá thư của Alice không cần giả sử như vậy. Cứ đưa ra một danh sách, đủ hay chưa cũng được, lá thư dẫn ta đến một số nguyên tố nằm ngoài danh sách. Chỉ có điều lá thư không nói ngay đó là số nào. Muốn biết, phải tách một số lớn thành thừa số, và đến truyện 9.7 ta sẽ mừng là việc ấy khó.

## Con đường đã đi

![Hình 6. Điều gì dựa vào điều gì. Lá thư cần hai sự thật, và chỉ một trong hai nói về cuốn album.](figs/06-vi.svg)

::: {.verse}
**Không có trang cuối**

| Nhân tem cả cuốn với nhau,
|     Con nào cũng khớp, trước sau vẫn vừa.
| Cộng thêm số một, thử chưa?
|     Chia đâu cũng thấy còn thừa một đây.
|
| Ắt còn thiếu một con này,
|     Dán vào, nhân lại, cuốn dày thiếu thêm.
| Dẫu cho dán suốt ngày đêm,
|     Vẫn còn thiếu một con tem ở ngoài.
:::

Bà trưởng bưu điện gỡ tấm biển "Đủ cả" trên tủ tem xuống, đem treo vào hũ mứt. Rồi bà hơ một chiếc phong bì trên hơi nước của ấm trà để gỡ tem dùng lại, và các con tem lần lượt rơi vào chậu. Nhìn tem thì biết ngay số nhà. Nhưng nếu chỉ thấy số nhà, có chắc biết được trên thư đã dán những con tem nào không?

## Bí mật toán học

> **Định lý.** Có vô hạn số nguyên tố. Nói cách khác: với mỗi danh sách hữu hạn các số nguyên tố $p_1,p_2,\ldots,p_k$, tồn tại một số nguyên tố không có trong danh sách.
>
> **Chứng minh.** Đặt $N=p_1\cdot p_2\cdots p_k+1$. Khi đó $N\ge2$, nên có một số nguyên tố $q$ chia hết $N$. Nếu $q$ có trong danh sách thì $q$ cũng chia hết tích $N-1$. Khi ấy $q$ chia hết hiệu $N-(N-1)=1$, mà không số nguyên tố nào chia hết 1. Vậy $q$ không có trong danh sách.

Chữ "nếu" trong chứng minh này không giả sử rằng danh sách đã đủ. Số nguyên tố $q$ đã được tìm ra rồi, ta chỉ hỏi số ấy có thể nằm ở đâu.

Các số nhỏ viết ở chân, như trong $p_1$ và $p_2$, chỉ để đánh số các số nguyên tố của danh sách: số thứ nhất, số thứ nhì, cho đến số cuối cùng mang chỉ số $k$. Dấu ba chấm thay cho những số ở giữa. Danh sách cũng có thể trống. Khi ấy tích được coi là 1, và $N=2$ dẫn đến số nguyên tố 2.

Chứng minh dùng một sự thật của Chương 7: số tự nhiên nào từ 2 trở lên cũng có ước nguyên tố. Chứng minh không hề nói $N$ là số nguyên tố, và cũng không thể nói thế, vì $30\,031=59\cdot509$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích cộng 1 | Nhà số 31 ngay sau nhà số 30, và 2, 3, 5 đều chưa bước tới | Một số không chia hết cho số nguyên tố nào trong danh sách |
| Mỗi danh sách, một số nguyên tố mới | Lá thư gửi cuốn album đóng kín | Không danh sách hữu hạn nào là đầy đủ |
| Tích cộng 1 có thể là hợp số | Nhà số 30 031 cần tem 59 và tem 509 | Đừng khẳng định nhiều hơn điều đã chứng minh |
| Số nguyên tố mới có thể nhỏ | Album 2, 7 thiếu 3 và 5 | "Mới" chỉ có nghĩa là "chưa có trong danh sách" |
| Vô hạn | Cuốn album không có trang cuối | Một câu nói về mọi danh sách hữu hạn, và không phải là một con số |

## Thử nghĩ xem

1. Một cuốn album có các tem 2, 3 và 7. Lá thư của Alice đến nhà số mấy, và album thiếu con tem nào? Dán con tem ấy vào rồi viết lại. Bây giờ thiếu những con nào?
2. Một cuốn album chỉ có tem 3 và tem 5. Số nhà mới là số chẵn. Điều đó có làm hỏng chứng minh không?
3. Các số nguyên tố có thể cách nhau rất xa. Hãy chứng tỏ mà không cần tính nhiều rằng 122, 123, 124 và 125 đều là hợp số. Gợi ý: $120=1\cdot2\cdot3\cdot4\cdot5$. Làm cách ấy, có tìm được một trăm hợp số liền nhau không?

::: {.answers}
**Lời giải.** 1. $2\cdot3\cdot7+1=43$, và 43 là số nguyên tố. Album mới 2, 3, 7, 43 cho $1806+1=1807=13\cdot139$, nên thiếu 13 và 139. 2. Không. $3\cdot5+1=16$ cần tem 2, mà tem 2 không có trong album. 3. Số 120 chia hết cho cả 2, 3, 4 và 5. Vậy $120+2$ chia hết cho 2, $120+3$ chia hết cho 3, $120+4$ chia hết cho 4 và $120+5$ chia hết cho 5. Cũng thế, lấy tích của tất cả các số từ 1 đến 101. Cộng tích ấy lần lượt với 2, 3, 4, ..., 101 thì được một trăm hợp số liền nhau. Sau chúng thế nào cũng lại có số nguyên tố, vì số nguyên tố không bao giờ hết.
:::

## Ghi chú lịch sử

**Nhiều hơn mọi số lượng cho trước.** Chứng minh này nằm trong bộ sách "Cơ sở" của Euclid, quyển thứ chín, mệnh đề 20. Euclid không nói "vô hạn". Ông viết rằng các số nguyên tố nhiều hơn mọi số lượng số nguyên tố cho trước. Ai đưa cho ông một danh sách thì nhận lại một số nguyên tố không có trong đó. Trong chứng minh, danh sách gồm ba số nguyên tố, gọi là A, B và C. Ông lấy số nhỏ nhất chia hết cho cả ba rồi cộng thêm một đơn vị. Sau đó ông xét kỹ hai trường hợp: số mới là số nguyên tố, hoặc không phải, và khi ấy có một số nguyên tố khác A, B, C chia hết số mới.

*Nguồn: Euclid, "Elements", quyển IX, mệnh đề 20, bản của D. E. Joyce, Đại học Clark.*

**Một con tem rất lớn.** Không ai làm xong được cuốn album, nhưng vẫn có người đi tìm những trang thật lớn. Tháng 10 năm 2024, người ta công bố số nguyên tố lớn nhất được biết đến khi ấy. Hãy nhân 136 279 841 thừa số 2 với nhau rồi bớt đi 1. Kết quả có 41 024 320 chữ số. Luke Durant ở San Jose, California, tìm ra số ấy nhờ các bộ xử lý đồ họa của máy tính, trong một dự án có nhiều người tình nguyện cùng tìm kiếm. Theo chứng minh trong truyện này, vẫn còn số nguyên tố lớn hơn.

*Nguồn: Great Internet Mersenne Prime Search, thông cáo ngày 21 tháng 10 năm 2024, mersenne.org.*
