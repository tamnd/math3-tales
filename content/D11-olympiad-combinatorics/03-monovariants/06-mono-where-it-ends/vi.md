---
title: Vàng, bạc, vàng, bạc
form: 2
quote: "Hôm nay tôi lên đứng đầu hàng bốn lần, mà chẳng lần nào có ai mừng."
by: "Một đồng xu bạc, vừa nói vừa thở"
---

Chiếc máy sô-cô-la trong góc phòng không nhận tiền. Máy chỉ đòi mọi thứ phải ngăn nắp.

Sau tấm kính là một máng gỗ, trong máng có sáu đồng xu to bằng thiếc, ba đồng sơn vàng (V) và ba đồng sơn bạc (B). Một ngón tay sắt chỉ vào đồng thứ tư tính từ trái sang. Dưới máng là một ngăn kéo đựng sô-cô-la. Bao giờ các đồng vàng nằm liền nhau, các đồng bạc cũng nằm liền nhau, thì ngăn kéo mới mở. Ai đói cứ việc kéo tay nắm, và một bàn tay gỗ trong máy sẽ làm như sau:

**Nhặt đồng xu dưới ngón tay sắt cùng với mọi đồng cùng loại nằm sát liền với nó. Nhấc cả khối ấy ra, dồn các đồng còn lại cho khít, rồi đặt khối vừa nhấc vào đầu bên trái.**

![Hình 1. Một lần kéo. Ngón tay sắt chỉ vào đồng thứ tư. Khối chứa đồng ấy gồm hai đồng vàng, và cả khối chuyển sang đầu bên trái.](figs/01-vi.svg)

Sáng hôm ấy bác Corbren vừa tra dầu cho máy, rồi xếp xu theo kiểu bác ưng nhất: vàng, bạc, vàng, bạc, vàng, bạc. Giáo sư Abel thì chưa ăn sáng. Ông nhìn mấy đồng xu, rồi ông nhìn sô-cô-la.

Bạn hãy lấy ba đồng xu loại này, ba đồng loại kia, thêm một que diêm làm ngón tay sắt. Xếp thứ tự nào cũng được, rồi kéo thử. Có phải xếp kiểu nào thì ngăn kéo cũng mở không?

## Sáu, năm, bốn, hai

Cả nhóm kéo máy, sau mỗi lần kéo Oliver lại đếm số khối. Một đồng đứng lẻ giữa hai đồng khác loại cũng tính là một khối.

| Lần kéo | Hàng xu | Từng khối một | Dưới ngón tay sắt | Số khối |
|---:|---|---|---|---:|
| 0 | VBVBVB | V, B, V, B, V, B | khối thứ tư | 6 |
| 1 | BVBVVB | B, V, B, VV, B | khối thứ tư | 5 |
| 2 | VVBVBB | VV, B, V, BB | khối thứ ba | 4 |
| 3 | VVVBBB | VVV, BBB | khối cuối | 2 |

Ngăn kéo trượt ra, và giáo sư có bữa sáng.

Oliver tin chắc rằng phải như vậy. Có hai loại xu thì có ít nhất hai khối, mà đúng hai khối là ngăn kéo mở. Một số nguyên cứ giảm mà không thể xuống dưới $2$ thì sẽ có lúc bằng $2$.

Cậu nói đúng, nếu lần kéo nào số khối cũng giảm. Trong lượt chơi này thì có giảm thật. Lượt nào cũng thế chăng? Muốn biết, phải xem bàn tay gỗ gây ra chuyện gì, dù thò vào chỗ nào.

## Đầu, giữa, cuối

Hai khối nằm cạnh nhau thì khác loại, vì nếu cùng loại thì chúng đã là một khối. Vậy dọc theo hàng xu, vàng và bạc cứ xen kẽ nhau. Nhấc một khối ở giữa ra thì hai khối hai bên cùng loại với nhau. Chúng bị dồn lại và nhập làm một.

![Hình 2. Năm trường hợp có thể xảy ra. Khối đóng khung là khối dưới ngón tay sắt, và khối ấy chuyển sang đầu bên trái. Hai số ở bên phải là số khối trước và sau.](figs/02-vi.svg)

Hãy nhìn dòng thứ hai trong hình, hàng BVBVVB có năm khối. Bàn tay gỗ nhấc VV ra, còn lại B, V, B, B. Hai khối sau cùng nhập làm một, nên chỉ còn ba khối, bớt hai. Rồi VV được đặt vào đầu bên trái, cạnh một đồng B, thành một khối riêng, thêm một. Vậy là bốn khối. Ở dòng thứ ba, hàng VVBVBB, đồng V lẻ bị nhấc ra, còn lại VV và BBB. Lần này V được đặt cạnh VV và nhập luôn vào đó, nên không thêm khối nào, và chỉ còn hai khối.

| Khối dưới ngón tay sắt | Ở chỗ cũ | Ở đầu bên trái | Số khối |
|---|---|---|---|
| khối đầu | bớt đi một khối | khối ấy quay lại | giữ nguyên |
| khối ở giữa | bớt một khối, hai khối bên cạnh nhập làm một: bớt cả thảy hai | thêm một, hoặc không thêm nếu gặp khối cùng loại | giảm 1 hoặc 2 |
| khối cuối, số khối lẻ | bớt một | không thêm, vì gặp khối cùng loại | giảm 1 |
| khối cuối, số khối chẵn | bớt một | thêm một | giữ nguyên |

Hai dòng cuối lại dựa vào chuyện vàng bạc xen kẽ. Số khối lẻ thì khối đầu và khối cuối cùng loại, số khối chẵn thì khối đầu và khối cuối khác loại.

Vậy số khối không bao giờ tăng. Số khối là một **nửa bất biến**, như trong chuyện những chiếc chuông: không bao giờ quay lui, nhưng được phép đứng yên. Ở hai dòng trong bảng, số khối đứng yên thật, và lý lẽ của Oliver hỏng đúng ở đó. Tổng của tấm bảng có những tấm lật thì lần kéo nào cũng tăng. Còn số khối chỉ giảm ở một số lần kéo, mà quả bóng lăn xuống cầu thang có thể đứng lại ở bất cứ bậc nào.

Vậy có một câu hỏi mới: số khối có thể đứng yên ở đâu?

## Ngón tay chỉ vào đồng thứ tư

Cái bảng đã cho biết phải tìm ở đâu. Số khối chỉ đứng yên khi ngón tay sắt chỉ vào khối đầu, hoặc chỉ vào khối cuối trong lúc số khối chẵn.

Khối đầu có thể nằm dưới ngón tay sắt không? Nếu có thì khối ấy kéo từ vị trí 1 đến ít nhất vị trí 4, tức là có ít nhất bốn đồng. Nhưng mỗi loại chỉ có ba đồng. Vậy chuyện này không bao giờ xảy ra.

Còn khối cuối? Nếu có thì khối ấy chiếm cả ba vị trí 4, 5 và 6, tức là gồm đủ ba đồng của loại mình. Ba đồng kia nằm phía trước, và như thế là vừa đúng hai khối. Ngăn kéo đã mở rồi.

Vậy chừng nào ngăn kéo còn đóng, ngón tay sắt còn chỉ vào một khối ở giữa, và lần kéo nào số khối cũng giảm. Từ $6$ xuống $2$ mất nhiều nhất bốn lần kéo. Thật ra ba lần là đủ cho mọi hàng xu, và vẽ cả hai mươi hàng ra thì thấy.

![Hình 3. Cả hai mươi hàng xu, khi ngón tay sắt chỉ vào đồng thứ tư. Mỗi tầng gồm những hàng có cùng số khối. Mỗi mũi tên xanh là một lần kéo, và mũi tên xanh nào cũng đi xuống. Mũi tên cam là những lần kéo khi ngăn kéo đã mở.](figs/03-vi.svg)

Xuống đến tầng dưới cùng thì số khối mới đứng yên. Ở đó VVVBBB và BBBVVV cứ mỗi lần kéo lại đổi chỗ cho nhau, mãi mãi, và ngăn kéo lúc nào cũng mở.

## Ngón tay trượt đi

Sô-cô-la ngon thật. Đến lượt thứ hai, giáo sư kéo tay nắm hăng đến nỗi máy kêu tách một tiếng, và ngón tay sắt chỉ sang đồng thứ năm.

"Nó vẫn thèm được đi đây đi đó mà," bác Corbren nói.

Giáo sư xếp một hàng mới rồi kéo. Lần này số khối đứng yên hai lần liền.

| Lần kéo | Hàng xu | Dưới ngón tay sắt | Số khối |
|---:|---|---|---:|
| 0 | VBVVBB | BB, khối cuối | 4 |
| 1 | BBVBVV | VV, khối cuối | 4 |
| 2 | VVBBVB | V, khối thứ ba | 4 |
| 3 | VVVBBB | BBB, khối cuối | 2 |

Sau đó số khối giảm tiếp, có phải là nhờ may không? Ta hãy giả sử số khối đứng yên mãi mãi trong khi ngăn kéo vẫn đóng. Khối đầu không thể nằm dưới ngón tay sắt, vì như thế phải có năm đồng. Vậy lần kéo nào cũng là khối cuối lên đầu, và số khối là số chẵn, tức là $4$ hoặc $6$. Không khối nào nhập với khối nào. Chúng chỉ đi vòng: khối cuối lên đầu, rồi đến khối áp cuối, cứ thế. Nếu có bốn khối thì sau bốn lần kéo, khối nào cũng đã có lần đứng cuối.

Nhưng khối cuối phải thế nào thì mới nằm dưới ngón tay sắt ở đồng thứ năm? Khối ấy phải chiếm ít nhất vị trí 5 và vị trí 6, tức là có ít nhất hai đồng. Suy ra cả bốn khối, khối nào cũng có ít nhất hai đồng, cộng lại là ít nhất

$$4\cdot2=8>6.$$

Trong máng không có nhiều xu đến thế. Nếu có sáu khối thì cần $6\cdot2=12$ đồng, lại càng thiếu. Vậy số khối không thể đứng yên mãi. Chậm nhất là ở lần kéo thứ tư, khối đứng cuối chỉ có một đồng, ngón tay sắt chỉ vào khối ngay trước đó, và số khối giảm. Thật ra số khối không bao giờ đứng yên quá hai lần kéo liền nhau, thử cả hai mươi hàng thì thấy.

![Hình 4. Muốn đứng yên mãi mãi khi ngón tay sắt chỉ vào đồng thứ năm, bốn khối phải có mỗi khối hai đồng. Còn hai chỗ bỏ trống.](figs/04-vi.svg)

## Ngón tay lại trượt lần nữa

Giáo sư đã ăn hết ba miếng, và cánh tay ông đang vào đà. Lại một tiếng tách. Ngón tay sắt chỉ vào đồng thứ sáu, đồng cuối cùng.

Hàng xu lúc ấy là VVBVBB. Ông kéo, ông kéo nữa, các khối lần lượt diễu qua, còn ngăn kéo thì không nhúc nhích. Kéo xong lần thứ bốn mươi, các đồng xu nằm y hệt như lúc đầu.

![Hình 5. Ngón tay sắt chỉ vào đồng thứ sáu thì hàng VVBVBB quay lại sau bốn lần kéo. Cả bốn hàng xu đều có bốn khối.](figs/05-vi.svg)

Khối cuối lúc nào cũng chứa đồng thứ sáu, dù khối ấy chỉ có một đồng. Vậy chẳng có gì chặn được vòng quay. Bốn khối, mỗi khối ít nhất một đồng, chỉ cần bốn đồng, mà trong máng có những sáu.

| Ngón tay ở đồng thứ | Khối cuối cần ít nhất | Bốn khối như thế cần | Khi ngăn kéo còn đóng, số khối có thể đứng yên |
|---:|---:|---:|---|
| 4 | 3 đồng | 12 đồng | không lần nào |
| 5 | 2 đồng | 8 đồng | nhiều nhất hai lần kéo |
| 6 | 1 đồng | 4 đồng | mãi mãi |

Khi ngón tay sắt chỉ vào đồng thứ sáu, hàng xu nào có bốn hay sáu khối thì ngăn kéo đóng mãi. Năm khối thì thành bốn, rồi cũng kẹt ở đó. Chỉ có sáu hàng gồm hai hoặc ba khối là mở được ngăn kéo.

![Hình 6. Số khối trong ba lượt chơi. Lượt thứ nhất giảm ngay, lượt thứ hai đứng yên rồi mới giảm, lượt thứ ba đứng yên mãi.](figs/06-vi.svg)

::: {.verse}
**Hàng xu quay về**

| Khối sau cùng nhảy lên đầu,
| Cả hàng nhường chỗ, nối nhau lùi dần.
| Bốn lần tôi kéo, bốn lần,
| Vẫn nguyên bốn khối, vẫn ngần ấy thôi.
| Số này biết nghỉ một hồi,
| Có khi nghỉ mãi, uổng ngồi đợi trông.
:::

## Con đường đã đi

Dấu hiệu của loại bài này là một con số không bao giờ tăng nhưng thỉnh thoảng lại đứng yên. Khi ấy chỉ có cái sàn thì chưa đủ. Hãy liệt kê những nước đi làm con số đứng yên, rồi đi theo chúng như thể từ nay chỉ còn những nước ấy. Hoặc là ở đó ta đã tới đích, hoặc là dọc đường có thứ gì đó không đủ, chẳng hạn số đồng xu, hoặc là ta tìm được một vòng quay không bao giờ hết.

![Hình 7. Con đường đã đi khi ngón tay sắt chỉ vào đồng thứ năm. Nếu ngón tay chỉ vào đồng thứ sáu thì ô cuối cùng hỏng.](figs/07-vi.svg)

Trường hợp sau cùng là trường hợp con số chẳng giúp được gì. Khi ngón tay sắt chỉ vào đồng thứ sáu, số khối vẫn không bao giờ tăng. Có điều, câu ấy chẳng giúp gì được cho người đang đói.

"Bây giờ làm sao lấy sô-cô-la ra đây?" giáo sư hỏi.

Bác Corbren xoay chiếc máy lại. Máy không có lưng. Xưa nay vẫn thế, bác bảo, chứ không thì bác cho sô-cô-la vào ngăn kéo bằng đường nào?

Thế là cả nhóm ngồi bệt xuống sàn sau lưng máy mà ăn. Tấm lật, viên bi, chiếc chốt, chiếc túi, quả trứng, nay thêm mấy đồng xu: lần nào đồ vật cũng là của bác Corbren, và lần nào cả nhóm cũng đi tìm một thứ chỉ đi theo một chiều. Trên chính bàn bếp nhà bạn thì tìm được gì nhỉ?

## Bí mật toán học

> **Luật.** Ba đồng vàng và ba đồng bạc nằm thành một hàng. Mỗi nước đi chuyển cả khối đồng cùng loại chứa đồng ở vị trí $k$ sang đầu bên trái.
>
> **Con số một chiều.** Gọi $c$ là số khối. $c$ không bao giờ tăng. $c$ chỉ giữ nguyên khi ta chuyển khối đầu, hoặc chuyển khối cuối trong lúc $c$ chẵn.
>
> **Lúc đứng yên.** Từ một nước đi nào đó trở đi, $c$ giữ nguyên mãi mãi. Nếu lúc ấy $c>2$ và ta luôn chuyển khối cuối thì $c\ge4$, và các khối lần lượt đứng cuối, không sót khối nào. Khi đứng cuối, mỗi khối chiếm các vị trí từ $k$ đến $6$, nên có ít nhất $7-k$ đồng.
>
> **Đếm xu.** Với $k=4$ và $k=5$, khối đầu không bao giờ chứa đồng ở vị trí $k$, còn $4(7-k)$ bằng $12$ hoặc $8$, nhiều hơn $6$ đồng xu. Vậy bắt đầu kiểu nào $c$ cũng xuống $2$. Với $k=6$, hàng VVBVBB quay vòng mãi với $c=4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Con số không tăng vẫn có thể đứng yên | Quả bóng trên bậc cầu thang | Đừng tưởng lần đứng yên đầu tiên là đã xong |
| Hỏi xem khối nằm ở đâu | Đầu, giữa, cuối | Kiểm tra mọi nước đi bằng một danh sách ngắn |
| Tìm những chỗ con số đứng yên | Ngón tay sắt chỉ vào khối cuối | Biết lúc kết thúc có thể trông ra sao |
| Giả sử con số đứng yên mãi | Bốn khối đi vòng | Biết mỗi khối phải có những gì |
| Đếm xu | Tám chỗ mà chỉ có sáu đồng | Chứng tỏ sự đứng yên phải chấm dứt |
| Sự đứng yên không bao giờ hết | Vòng tròn bốn hàng xu | Thấy khi nào con số không giúp được |

## Thử nghĩ xem

1. Ngón tay sắt chỉ vào đồng thứ năm, hàng xu là BVVBVB. Hãy kéo cho đến khi ngăn kéo mở, mỗi lần đều ghi lại số khối.
2. Ngón tay sắt chỉ vào đồng thứ hai. Hãy tìm một hàng xu không bao giờ mở được ngăn kéo. Còn nếu ngón tay chỉ vào đồng thứ ba thì sao?
3. Bây giờ có bốn đồng vàng và bốn đồng bạc, ngón tay sắt chỉ vào đồng thứ bảy. Ngăn kéo có thể đóng mãi không?

::: {.answers}
**Lời giải.** 1. BVVBVB, VBVVBB, BBVBVV, VVBBVB, VVVBBB. Số khối lần lượt là 5, 4, 4, 4, 2. 2. Với hàng VVBBBV, ngón tay ở đồng thứ hai chỉ vào khối đầu. Khối ấy được nhấc ra rồi đặt lại chỗ cũ, và chẳng có gì thay đổi. Ở đồng thứ ba thì không thể như vậy: khối đầu phải có ba đồng, tức là đủ cả loại ấy, và như thế chỉ có hai khối. Khối cuối thì còn phải có tới bốn đồng. Vậy khi ngón tay chỉ vào đồng thứ ba, số khối cũng giảm cho đến khi ngăn kéo mở. 3. Có thể. Lúc này khối cuối chỉ cần hai đồng, và bốn khối như thế cần đúng tám đồng. Hàng VVBBVVBB thành BBVVBBVV, rồi lại thành VVBBVVBB.
:::

## Ghi chú lịch sử

**Ngân hàng Oslo.** Những đồng xu trong truyện đến từ kỳ thi Olympic Toán học Quốc tế năm 2022, tổ chức ở thành phố Oslo nước Na Uy. Trong đề, Ngân hàng Oslo đúc hai loại xu, bằng nhôm (A) và bằng đồng (B). Marianne có mỗi loại $n$ đồng xếp thành một hàng, và cô cứ lặp đi lặp lại việc chuyển khối dài nhất chứa đồng thứ $k$ tính từ trái sang đầu bên trái. Đề bài cho xem bốn hàng với $n=4$ và $k=4$: AABBBABA, BBBAAABA, AAABBBBA, BBBBAAAA. Yêu cầu là tìm mọi cặp $n$ và $k$ sao cho bắt đầu kiểu nào cũng có lúc $n$ đồng đầu tiên cùng một loại. Vàng và bạc của chúng ta ứng với A và B trong đề. Vậy chữ B trong đề là đồng, còn chữ B trong truyện là bạc. Chiếc máy của chúng ta có $n=3$.

*Nguồn: Olympic Toán học Quốc tế, đề thi ngày thứ nhất, 11 tháng 7 năm 2022, Bài 1, imo-official.org.*
