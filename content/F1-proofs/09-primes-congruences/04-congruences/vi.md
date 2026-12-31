---
title: Chiếc đồng hồ bảy giờ
form: 2
quote: "Tôi đếm suốt đêm, và sáng ra vẫn khôn đúng bằng tối qua."
by: "Chiếc đồng hồ trên cửa ra sân, nếu biết nói"
---

Cạnh cửa ra sân có một cần gạt bằng đồng, phía trên cửa treo chiếc đồng hồ có bảy giờ, từ 0 đến 6. Mỗi bưu kiện đi ra thì gạt cần một cái, và kim nhích thêm một giờ. Xe chở được bảy kiện. Khi kim về 0, người đánh xe hô "Đầy!" rồi cho xe chạy, và chiếc xe sau được đẩy vào cửa.

Sáng thứ Năm, bà trưởng bưu điện ngước nhìn đồng hồ. Kim chỉ số 3, y như tối hôm trước, và trên xe có ba kiện. Mọi thứ đâu vào đấy. Chỉ có điều bà hơi mệt, vì suốt đêm có tiếng gì cứ lách cách bên dưới phòng ngủ. Trên cần gạt còn vướng mấy sợi lông đen.

::: {.verse}
**Ca đêm**

| Mèo ngồi bên cần gạt,
| Cạch một cái, kim trôi.
| Lại cạch thêm cái nữa,
| Suốt đêm chẳng chịu thôi.
|
| Hàng trăm kiện trong gió
| Đi qua chẳng ai hay.
| Sáng ra nhìn mặt số:
| Vẫn số ba, lạ thay!
|
| Đủ bảy lần là hết,
| Kim quay lại chỗ xưa.
| Đã mấy vòng, ai biết?
| Mèo ngủ, chẳng buồn thưa.
:::

![Hình 1. Chiếc đồng hồ trên cửa ra sân. Kim cho biết trên chiếc xe chưa đầy đang có mấy kiện.](figs/01-vi.svg)

Euclid đã gạt bao nhiêu lần? Đồng hồ không biết. Gạt 7 lần thì kim về số 3, mà 70 lần hay 700 lần thì cũng thế. Nhưng có một điều đồng hồ nói được, và nói chắc chắn: số lần gạt là một bội của 7. Nếu không thì kim đã đứng ở chỗ khác.

## Những số mà đồng hồ không phân biệt được

Chiếc xe chở ba kiện được cho đi trước, kim được vặn về 0. Rồi Oliver đứng cần gạt đến trưa. Khi người đánh xe cuối cùng hỏi đã có bao nhiêu kiện đi ra, Oliver ngước lên và đáp: ba kiện. Thật ra là 52. Nhưng đồng hồ cũng không nói dối. Trong 52 kiện, đồng hồ giữ lại 3, là phần không nằm trên chiếc xe đầy nào: $52=7\cdot7+3$.

Vậy mỗi giờ đại diện cho rất nhiều số cùng một lúc. Kim chỉ số 3 sau 3 kiện, sau 10, 17, 24 kiện, và cả sau 52 kiện. Đi từ số này đến số kia trong đám ấy bao giờ cũng hết một số vòng trọn.

![Hình 2. Mỗi giờ gom các số của mình. Các số trên cùng một tia hơn kém nhau những vòng trọn, mỗi vòng bảy.](figs/02-vi.svg)

Có hai cách để nói rằng đồng hồ không phân biệt được hai số. Có thể nói: chia cho 7 thì hai số có cùng số dư. Hoặc có thể nói: hiệu của hai số là bội của 7. Hai câu ấy có phải là một không? Nếu cả hai cùng dư 3 thì khi trừ, hai phần 3 mất đi, chỉ còn những nhóm bảy đầy. Ngược lại, nếu hiệu gồm toàn nhóm bảy thì từ số này đến số kia là những vòng trọn, kim đi rồi lại về chỗ cũ, nên số dư như nhau. Vậy hai câu luôn cùng đúng hoặc cùng sai.

Hai số như thế gọi là **đồng dư modulo 7**. Ta viết $52\equiv3\pmod7$. Ba gạch thay cho hai gạch là lời nhắc: hai số này không bằng nhau, chỉ có đồng hồ coi chúng như nhau.

Đồng hồ còn chạy lùi được. Nếu kim đang ở 0 mà có người lấy một kiện từ chiếc xe đầy mang trở vào nhà thì kim lùi về 6. Vậy $-1\equiv6\pmod7$, và hiệu của chúng đúng là 7.

## Tính bằng phần còn lại

Buổi chiều có thêm 40 kiện đi ra. Nếu đồng hồ bắt đầu từ 0 thì riêng 40 kiện ấy đưa kim đến 5, vì $40=5\cdot7+5$. Trưa nay kim đang ở 3. Cô bé Alice đặt ngón tay vào số 3, đếm thêm 5, đi ngang qua số 0 và dừng ở số 1. Mà 92 đúng là $13\cdot7+1$. Chẳng ai cần biết đã có bao nhiêu xe đầy. Xe đầy thêm xe đầy thì vẫn là xe đầy.

Còn phép nhân thì sao? Bà trưởng bưu điện muốn biết sau 40 buổi sáng như thế, mỗi buổi 52 kiện, kim sẽ ở đâu, nếu cứ gạt liền một mạch. Oliver tính $52\cdot40=2080$ rồi đem chia. Dư 1. Alice thì nhân hai giờ với nhau, $3\cdot5=15$, và trên đồng hồ 15 là 1. Có thể chỉ là may.

Cô vẽ 2080 kiện thành một hình chữ nhật, dài 52, rộng 40, rồi cắt ở chỗ hết các nhóm bảy đầy.

![Hình 3. 52 nhân 40 chia làm bốn mảnh. Trong ba mảnh, có một cạnh gồm toàn nhóm bảy. Chỉ góc nhỏ 3 nhân 5 mới có thể để lại số dư.](figs/03-vi.svg)

| Mảnh | Bao nhiêu kiện | Có đầy các xe không? |
|---|---:|---|
| 49 · 35 | 1715 | có |
| 49 · 5 | 245 | có |
| 3 · 35 | 105 | có |
| 3 · 5 | 15 | đầy hai xe, còn lại 1 kiện |

Ba mảnh đầu đều có một cạnh là bội của 7, nên cả mảnh cũng là bội của 7. Đồng hồ chỉ nhìn thấy góc nhỏ, và góc nhỏ chính là tích của hai số dư. Điều này không phụ thuộc vào 52 và 40. Số nào cũng gồm những nhóm bảy đầy và một số dư, nên tích nào cũng chia được làm bốn mảnh như thế. Ta được phép lấy số dư **trước** khi cộng hay nhân.

## Hóa đơn của ông thợ in

Gần tối, ông thợ in gửi hóa đơn đến. Ông đã giao 2026 tờ tem, mỗi tờ 38 xu, và đòi 76 998 xu. Bà trưởng bưu điện biết tính ông thợ in của mình. Chính ông đã in ra những con tem số 1. Nhưng sau chiếc phong bì hôm thứ Ba, bà chẳng còn bụng dạ nào mà nhân nữa.

Dưới chiếc đồng hồ có một ngăn kéo đựng những mặt số khác. Alice lấy mặt số có chín giờ. Cô chọn số chín là vì cách ta viết các con số. Mười hơn chín 1 đơn vị, một trăm hơn 99 cũng 1 đơn vị, một nghìn hơn 999 cũng 1 đơn vị. Vậy trên mặt số này, 10, 100 và 1000 đều đứng ở 1.

![Hình 4. Số 2026 trên đồng hồ chín giờ. Mỗi nghìn, mỗi trăm, mỗi chục chỉ để lại 1. Cộng lại thì được tổng các chữ số.](figs/04-vi.svg)

Số 2026 gồm hai nghìn, 0 trăm, hai chục và sáu đơn vị. Trên đồng hồ chín giờ, số ấy thành $2+0+2+6=10$, mà 10 là 1. Muốn biết một số đứng ở đâu, chỉ việc cộng các chữ số của số ấy. Cũng thế, 38 cho $3+8=11$, tức là 2. Vậy tích đúng phải đứng ở $1\cdot2=2$. Còn hóa đơn? Số 76 998 có tổng các chữ số là 39, rồi $3+9=12$, rồi 3.

Kim của hóa đơn ở số 3, kim của tích đúng ở số 2. Vậy hóa đơn sai. Chưa ai nhân 2026 với 38 mà vẫn chắc chắn là sai.

Ông thợ in xin lỗi và gửi hóa đơn khác. Lần này là 76 898 xu. Cộng các chữ số được 38, rồi 11, rồi 2. Oliver với lấy bút định viết chữ "đúng". Đồng hồ đã đồng ý rồi còn gì?

Alice lắp lại mặt số bảy giờ. Ở đó 2026 đứng ở 3, vì $2026=289\cdot7+3$, và 38 cũng đứng ở 3. Tích đứng ở 9, tức là ở 2. Nhưng $76\,898=10\,985\cdot7+3$ lại đứng ở 3.

| | Phải đứng ở | Hóa đơn đầu, 76 998 | Hóa đơn sau, 76 898 |
|---|---:|---:|---:|
| Đồng hồ chín giờ | 2 | 3 | 2 |
| Đồng hồ bảy giờ | 2 | 5 | 3 |

![Hình 5. Hóa đơn thứ hai trước hai đồng hồ. Đồng hồ chín giờ không thấy gì, đồng hồ bảy giờ thấy có chỗ sai.](figs/05-vi.svg)

Hóa đơn thứ hai cũng sai. Số đúng là 76 988. Ông thợ in đã viết đổi chỗ hai chữ số 8 và 9, mà tổng các chữ số thì không để ý đến chỗ đứng.

Vậy đừng đòi hỏi đồng hồ quá nhiều. Hai số đứng ở hai giờ khác nhau thì khác nhau, không cãi được. Hai số đứng cùng một giờ thì có thể bằng nhau, cũng có thể hơn kém nhau những vòng trọn. Đồng hồ kết tội được một hóa đơn. Nhưng đồng hồ không minh oan được cho hóa đơn nào.

## Một việc không làm được

Trên đồng hồ nào ta cũng cộng, trừ, nhân được. Oliver đoán là cũng giản ước được. Nếu $2\cdot a$ và $2\cdot b$ đứng cùng một giờ thì $a$ và $b$ có phải đứng cùng một giờ không? Trên mặt số sáu giờ, $2\cdot3=6$ đứng ở 0, và $2\cdot0$ cũng đứng ở 0. Nhưng 3 và 0 là hai giờ khác nhau. Số sáu gồm một số 2 và một số 3, mà thừa số 2 đã mang sẵn một phần đến rồi.

![Hình 6. Đồng hồ sáu giờ. Hai lần 3 và hai lần 0 rơi vào cùng một giờ.](figs/06-vi.svg)

Trên đồng hồ bảy giờ thì số 2 ấy vô hại. Nếu $2a-2b=2\cdot(a-b)$ chia hết cho 7 thì theo bổ đề Euclid (truyện 9.1), 2 chia hết cho 7 hoặc $a-b$ chia hết cho 7, mà 2 thì không. Vậy $a$ và $b$ đứng cùng một giờ. Khi số giờ là số nguyên tố, ta giản ước được mọi thừa số không đứng ở 0.

## Con đường đã đi

![Hình 7. Điều gì dựa vào điều gì. Từ một câu về những vòng trọn mà ra cách tính, phép thử bằng số chín và giới hạn của phép thử ấy.](figs/07-vi.svg)

::: {.verse}
**Điều đồng hồ biết**

| Số to đến mấy cũng quên,
|     Đồng hồ chỉ giữ một bên phần thừa.
| Đem nhân, đem cộng, vẫn vừa,
|     Giờ ra đúng chỗ, như chưa quên gì.
|
| Kim mà lệch với tờ ghi,
|     Thì tờ ghi ấy sai đi rõ rồi.
| Còn khi kim khớp mà thôi,
|     Khoan mừng, biết đúng hay rồi vẫn sai?
:::

Trong ngăn kéo còn một thứ nữa, một tay quay nhỏ có đề chữ "nhân". Vặn tay quay vào sau lưng đồng hồ thì kim không nhích từng giờ một nữa. Mỗi vòng quay, giờ đang chỉ được nhân với một số định trước. Oliver đặt tay quay ở số 3 và kim ở số 1. Cứ quay, quay mãi, kim sẽ đi những đâu, và có khi nào trở về số 1 không?

## Bí mật toán học

> **Đồng dư.** Cho số tự nhiên $n\ge1$. Hai số nguyên $a$ và $b$ đồng dư modulo $n$ nếu $n\mid a-b$. Ta viết $a\equiv b\pmod n$. Điều này xảy ra khi và chỉ khi $a$ và $b$ có cùng số dư khi chia cho $n$.
>
> **Tính toán.** Nếu $a\equiv a'$ và $b\equiv b'\pmod n$ thì $a+b\equiv a'+b'$, $a-b\equiv a'-b'$ và $a\cdot b\equiv a'\cdot b'\pmod n$. Do đó $a^k\equiv(a')^k\pmod n$ với mọi số tự nhiên $k$.

Ký hiệu $a\equiv b\pmod n$ đọc là "$a$ đồng dư với $b$ modulo $n$". Số $n$ là số giờ trên mặt đồng hồ. Dấu phẩy nhỏ trong $a'$ chỉ cho biết đó là một số khác đứng thay cho $a$.

Với phép nhân, chỉ cần một dòng:

$$ab-a'b'=a\cdot(b-b')+(a-a')\cdot b'.$$

Cả hai dấu ngoặc đều là bội của $n$, nên cả vế phải cũng thế. Đồng dư là một quan hệ tương đương theo nghĩa của Chương 6. Mỗi lớp đồng dư là một giờ cùng với mọi số của giờ ấy.

**Quy tắc số chín.** Vì $10\equiv1\pmod9$ nên mọi lũy thừa của mười đều đồng dư với $1$. Vậy mỗi số đồng dư modulo $9$ với tổng các chữ số của số ấy.

**Một lời cảnh báo.** Từ $c\cdot a\equiv c\cdot b\pmod n$ chưa thể suy ra $a\equiv b\pmod n$. Muốn suy ra được, cần $c$ và $n$ nguyên tố cùng nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đồng dư modulo 7 | Trên xe vẫn ba kiện, mặc cho mèo gạt cả đêm | Chỉ phần còn lại là đáng kể |
| Cùng số dư, hay hiệu là bội của 7 | Từ số này đến số kia là những vòng trọn | Hai cách nói một điều |
| Lấy số dư trước khi nhân | Góc nhỏ 3 nhân 5 | Tính tích lớn mà không cần số lớn |
| Tổng các chữ số | Mỗi chục, mỗi trăm chỉ để lại 1 | Thử nhanh một phép tính |
| Đồng hồ không minh oan được | Hóa đơn có hai chữ số đổi chỗ | Đừng coi phép thử đã qua là chứng minh |

## Thử nghĩ xem

1. Chữ số tận cùng của $7^{100}$, tức là tích của một trăm số 7, là chữ số nào? Đồng hồ mấy giờ giúp được ta?
2. Có người bảo $4372\cdot59=257\,848$. Hãy thử lại bằng số chín.
3. Trên đồng hồ bảy giờ, 10 và 3 đứng cùng một chỗ. Có được thay số mũ 10 trong $2^{10}$ bằng 3 không? Hãy tính cả hai lũy thừa rồi so hai giờ.

::: {.answers}
**Lời giải.** 1. Chữ số tận cùng là giờ trên đồng hồ mười giờ. Ở đó $7\cdot7=49$ đứng ở 9, và $9\cdot9=81$ đứng ở 1. Vậy bốn số 7 cho ta 1, mà một trăm số 7 là 25 nhóm bốn. Chữ số tận cùng là 1. 2. Số 4372 có tổng các chữ số là 16, đứng ở 7. Số 59 có tổng 14, đứng ở 5. Tích phải đứng ở $35$, tức là ở 8. Nhưng 257 848 có tổng 34, đứng ở 7. Vậy sai. (Số đúng là 257 948.) 3. Không. $2^3=8$ đứng ở 1, còn $2^{10}=1024=146\cdot7+2$ đứng ở 2. Số mũ không phải là một giờ. Số mũ đếm số lần nhân.
:::

## Ghi chú lịch sử

**Số 8 để riêng ra.** Phép thử bằng số chín có từ lâu. Fibonacci, người Ý, dùng nó trong cuốn "Liber abaci" năm 1202. Ông chia 13 976 cho 23, được 607 và còn dư 15. Có đúng không? Theo số chín, 13 976 cho 8, và ông dặn người đọc để riêng số 8 ấy ra. Số 607 cho 4, số 23 cho 5. Tích của chúng là 20, tức là 2. Cộng thêm phần dư 15 thì $2+15=17$, lại cho 8, đúng bằng số đã để riêng.

*Nguồn: Jeff Miller và các cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (C)", mục "Casting out nines", MacTutor History of Mathematics Archive.*
