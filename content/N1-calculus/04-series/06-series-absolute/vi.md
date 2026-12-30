---
title: Tờ hóa đơn đổi ý
form: 2
quote: "Tôi có bảo tôi là 0,693 đâu. Tôi bảo còn tùy ai đọc trước."
by: "Tờ hóa đơn của cánh cổng, khi bị hỏi lúc ăn sáng"
---

Hai người cộng cùng một tờ hóa đơn suốt đêm, và đến bữa sáng thì có hai con số. Đó là hóa đơn của cánh cổng mới. Cổng đi ra một mét thì bà thợ nề Dolsemm tính $1$ đồng, cổng lui vào một mét thì bác trả lại $1$ đồng. Bác thấy thế là công bằng. Cổng ra $1$ mét, vào $\frac12$, ra $\frac13$, vào $\frac14$, và cứ thế, mỗi nhịp ghi trên một tờ phiếu nhỏ. Con mèo Euclid đã làm phiếu văng tứ tung.

"Khoảng $0{,}693$ đồng," Alice nói. "Khoảng $0{,}347$ đồng," Oliver nói, mặt tươi hẳn, vì người phải trả là cậu. Hai người xếp phiếu cạnh nhau. Vẫn là hóa đơn ấy. Không thiếu tờ nào, không tờ nào bị tính hai lần, và chẳng ai cộng sai.

![Hình 1. Cùng những tờ phiếu, hai thứ tự. Alice lấy xen kẽ một phiếu thu, một phiếu hoàn. Oliver cứ sau một phiếu thu thì lấy hai phiếu hoàn.](figs/01-vi.svg)

Sao một tờ hóa đơn lại có hai cái tổng đều đúng?

## Hai dãy phiếu

Alice xếp phiếu theo thứ tự các nhịp: phiếu thu, phiếu hoàn, phiếu thu, phiếu hoàn. Oliver thì thích được hoàn tiền. Cậu lấy phiếu thu đầu tiên trong số còn lại, rồi lấy hai phiếu hoàn đầu tiên trong số còn lại, xong làm lại từ đầu:

$$1-\frac12-\frac14+\frac13-\frac16-\frac18+\frac15-\frac1{10}-\frac1{12}+\cdots$$

Trong dãy của cậu, tờ phiếu nào rồi cũng tới lượt. Phiếu thu $\frac1{99}$ sẽ tới, phiếu hoàn $\frac1{100}$ sẽ tới, và mỗi tờ chỉ một lần. Một dãy gồm đúng những số hạng cũ nhưng theo thứ tự khác được gọi là một **cách sắp xếp lại** của chuỗi.

| Số phiếu đã dùng | Tổng riêng của Alice | Tổng riêng của Oliver |
|---:|---:|---:|
| 3 | 0,833 | 0,250 |
| 30 | 0,677 | 0,334 |
| 300 | 0,691 | 0,345 |
| 3000 | 0,693 | 0,346 |

![Hình 2. Các tổng riêng sau 1 đến 30 phiếu. Dãy nào cũng lắng dần về một mức, nhưng là hai mức khác nhau.](figs/02-vi.svg)

Ở trường ta học rằng đổi chỗ các số hạng thì tổng không đổi. Với mười tờ phiếu thì đúng, với mười triệu tờ cũng đúng. Bắt đầu kiểu gì thì cuối cùng bạn cũng cầm đủ cả xấp trong tay. Nhưng hóa đơn vô tận làm gì có lúc cuối cùng để mà cầm đủ. Chỉ có những tổng riêng ghi dọc đường, và con số mà chúng tiến về. Mà Oliver thì đi một con đường khác.

## Bữa sáng có thêm cái kéo

Hay là tổng của cậu cũng thế, chỉ tới muộn hơn? Alice lấy kéo, cứ ba tờ thì cắt dãy của Oliver một nhát. Trong mỗi mảnh, cô gom phiếu thu và phiếu hoàn đầu tiên vào một ngoặc:

$$\Big(1-\frac12\Big)-\frac14+\Big(\frac13-\frac16\Big)-\frac18+\Big(\frac15-\frac1{10}\Big)-\frac1{12}+\cdots$$

Trong mỗi ngoặc, phiếu hoàn bằng nửa phiếu thu, nên còn lại một nửa:

$$\frac12-\frac14+\frac16-\frac18+\frac1{10}-\frac1{12}+\cdots=\frac12\Big(1-\frac12+\frac13-\frac14+\cdots\Big)$$

Trong ngoặc cuối cùng là hóa đơn của Alice. Vậy tổng của Oliver đúng bằng một nửa tổng của cô, chứ không phải các con số trong bảng tình cờ giống thế. (Đặt ngoặc như thế thì được phép. Không tờ phiếu nào bị dời chỗ. Ta chỉ bỏ qua vài tổng riêng dọc đường. Mỗi tổng riêng bị bỏ qua chỉ khác tổng riêng kế tiếp đúng một tờ phiếu, mà các tờ phiếu thì tiến về $0$.)

Thế nửa kia đi đâu? Cứ đếm phiếu. Khi mỗi người đã dùng $300$ tờ, Alice lấy $150$ phiếu thu và $150$ phiếu hoàn, còn Oliver chỉ mới lấy $100$ phiếu thu mà đã lấy $200$ phiếu hoàn. Những phiếu thu cậu chưa lấy rồi sẽ tới. Nhưng tới lúc ấy cậu lại đã lấy trước thêm nhiều phiếu hoàn khác. Phần hoàn thì lúc nào cậu cũng lấy trước, và vì không có tờ cuối cùng nên chẳng bao giờ cậu phải bù lại.

## Hai cái túi

Alice bèn làm điều mà người cẩn thận vẫn làm với hóa đơn lẫn lộn. Cô bỏ hết phiếu thu vào một túi, hết phiếu hoàn vào túi khác.

| Số phiếu trong mỗi túi | Túi thu $1+\frac13+\frac15+\cdots$ | Túi hoàn $\frac12+\frac14+\frac16+\cdots$ |
|---:|---:|---:|
| 10 | 2,13 | 1,46 |
| 1000 | 4,44 | 3,74 |
| $100\,000$ | 6,74 | 6,05 |

Các phiếu hoàn là một nửa của $1,\frac12,\frac13,\ldots$, tức các bậc nhô của chồng đá phẳng trên cầu. Những bậc ấy cộng lại thì vượt mọi con số, nên một nửa của chúng cũng thế. Phiếu thu nào cũng lớn hơn phiếu hoàn đứng ngay sau, nên túi thu lúc nào cũng nhiều hơn. Vậy chẳng túi nào đầy được. Tổng của hóa đơn này tùy vào chuyện người ta rút phiếu từ mỗi túi nhanh hay chậm.

Hãy so với một hóa đơn mà tờ thứ $n$ là $\frac1{n^2}$ thay vì $\frac1n$. Lần này túi nào cũng có mức đầy: số tiền trong túi dâng dần đến mức ấy mà không bao giờ vượt qua. Túi thu có mức đầy khoảng $1{,}2337$, túi hoàn khoảng $0{,}4112$. Ở đây thứ tự không làm hại được gì.

Vì sao? Hãy xem túi thu trước. Theo thứ tự cũ, các tờ phiếu là $1,\frac19,\frac1{25},\frac1{49},\frac1{81}$ và tiếp tục như thế. Có người xáo lên, và dãy mới bắt đầu bằng $\frac1{81},1,\frac1{25},\frac19$. Cả bốn tờ này đều nằm trong năm tờ đầu của dãy cũ. Vậy cộng bốn tờ lại không thể hơn năm tờ kia cộng lại, mà năm tờ ấy thì dưới $1{,}2337$. Dãy mới có bắt đầu kiểu khác thì cũng vậy, những tờ đầu của nó đều nằm trong một đoạn đầu nào đó của dãy cũ. Thế nên không tổng riêng nào của dãy mới vượt được tổng của dãy cũ.

Bây giờ lật ngược lại. Xáo dãy mới về chỗ cũ thì được dãy cũ. Vậy không tổng riêng nào của dãy cũ vượt được tổng của dãy mới. Hai tổng chẳng cái nào lớn hơn cái nào, nên chúng bằng nhau. Túi hoàn cũng vậy.

Do đó, dù xếp cả hóa đơn theo thứ tự nào, tiền thu tiến về $1{,}2337$, tiền hoàn tiến về $0{,}4112$, và tổng riêng tiến về hiệu của hai số, khoảng $0{,}8225$.

![Hình 3. Bên trái, hai túi của hóa đơn cánh cổng: chúng vượt mọi con số. Bên phải, hai túi của hóa đơn bình phương: túi nào cũng có mức đầy.](figs/03-vi.svg)

Muốn biết cả hai túi có mức đầy hay không, bạn bỏ hết dấu trên các tờ phiếu rồi cộng lại. Nếu chuỗi các độ lớn $\lvert a_1\rvert+\lvert a_2\rvert+\cdots$ hội tụ, chuỗi ban đầu gọi là **hội tụ tuyệt đối**. Khi đó chuỗi có tổng, và thứ tự nào cũng cho cùng một tổng. Nếu chuỗi hội tụ mà chuỗi các độ lớn không hội tụ, chuỗi gọi là **bán hội tụ**, hay hội tụ có điều kiện. Ở đó vẫn có thể cho mười tờ phiếu đổi chỗ: khi cả mười tờ đã dùng xong thì các tổng riêng lại như cũ. Nhưng nếu xáo mãi không thôi, như Oliver, thì tổng có thể đổi.

![Hình 4. Hóa đơn bình phương theo hai thứ tự. Sau 90 phiếu, hai tổng riêng đã sát nhau. Chúng cùng tiến về một tổng, khoảng 0,822.](figs/04-vi.svg)

## Oliver đặt một cái tổng

Nếu tổng tùy vào thứ tự thì biết đâu có thể đặt trước một cái tổng, như đặt bánh. Bác Dolsemm đặt $2$ đồng, xem thử chuyện gì xảy ra. Oliver nghĩ ra một quy tắc, ngắn thôi: chừng nào chưa vượt $2$ thì lấy phiếu thu tiếp theo. Vừa vượt $2$ thì lấy phiếu hoàn tiếp theo.

Cậu cần tám phiếu thu, từ $1$ đến $\frac1{15}$, và đứng ở $2{,}022$. Rồi cậu lấy phiếu hoàn $\frac12$, tụt xuống $1{,}522$. Rồi thêm mười ba phiếu thu nữa, đến $\frac1{41}$, và cậu ở $2{,}004$. Rồi đến phiếu hoàn $\frac14$, và cứ thế.

![Hình 5. Hóa đơn của cánh cổng tiến về 2. Tổng riêng leo lên bằng những phiếu thu nhỏ, vượt 2 một chút, rồi tụt xuống bằng một phiếu hoàn.](figs/05-vi.svg)

Vì sao cứ thế mãi được, và vì sao lại tiến về $2$? Cậu luôn leo lại được, vì túi thu không bao giờ cạn. Phiếu trong mỗi túi được lấy theo thứ tự, nên tờ nào cũng tới lượt. Và cậu chỉ vượt $2$ nhiều nhất bằng đúng tờ phiếu vừa đưa cậu qua. Các tờ phiếu tiến về $0$, nên sai lệch cũng thế. Trong lý lẽ này, số $2$ chẳng có vai trò gì riêng. Vẫn những tờ phiếu ấy, cậu đặt được $0$, hay $1000$, hay âm $7$.

::: {.verse}
**Hai con số**

| Phiếu nằm đủ cả trên bàn,
| Phiếu hoàn rút trước, tổng tan nửa rồi.
| Mười tờ xếp ngược xếp xuôi,
| Cộng xong vẫn số cũ ngồi nguyên đây.
| Còn như vô tận phiếu này,
| Xếp sao thì tổng sẽ xoay theo mình.
:::

Chuyện này có ích cả với hạt muối. Tinh thể muối gồm những nguyên tử mang điện, dương và âm xen kẽ theo mọi hướng, và người ta cộng tác động của tất cả để biết một nguyên tử được giữ chặt đến đâu. Tổng ấy không hội tụ tuyệt đối. Vì vậy sách phải ghi rõ cộng theo thứ tự nào, chẳng hạn theo những hình lập phương lớn dần quanh nguyên tử ấy. Còn khi một tổng hội tụ tuyệt đối, bạn có thể chia phiếu cho một trăm máy tính, và máy nào cộng phần mình lúc nào cũng được.

## Con đường đã đi

![Hình 6. Hỏi gì trước khi xáo phiếu của một hóa đơn.](figs/06-vi.svg)

Vậy bữa sáng hôm ấy ai đúng? Hai người đều cộng không sai, nhưng cánh cổng chỉ đi theo một thứ tự: ra, vào, ra, vào. Đó là thứ tự của hóa đơn này, và Oliver trả $0{,}693$ đồng.

::: {.verse}
**Hai cái túi**

| Phiếu thu một túi để riêng,
| Phiếu hoàn một túi kề liền một bên.
| Hai bên đều có mức, nên
| Cứ tha hồ xáo, tổng bền như xưa.
| Đổ hoài chẳng thấy đầy, thưa:
| Phải ghi thứ tự, kẻo lừa lẫn nhau.
:::

Dưới mấy cái đĩa còn một tờ giấy nữa. Ông trưởng làng muốn lát sàn cho nhà thu phí qua cầu. Chiều dài sàn là một tổng vô tận, chiều rộng cũng vậy. Muốn biết diện tích thì phải nhân chúng với nhau. Làm sao nhân hai hóa đơn khi chẳng tờ nào có dòng cuối cùng?

## Bí mật toán học

> Nếu $\sum\lvert a_n\rvert$ hội tụ thì $\sum a_n$ hội tụ, và mọi cách sắp xếp lại đều có cùng một tổng.
>
> **Định lý sắp xếp lại của Riemann.** Nếu $\sum a_n$ hội tụ mà $\sum\lvert a_n\rvert$ không hội tụ, thì với mỗi số thực $C$ có một cách sắp xếp lại có tổng bằng $C$.

Hai vạch $\lvert a_n\rvert$ là độ lớn của số hạng, không kể dấu, nên $\lvert-\frac12\rvert=\frac12$. Sắp xếp lại nghĩa là dùng mỗi số hạng đúng một lần. Hai cái túi là tổng $P$ của các số hạng dương và tổng $Q$ các độ lớn của số hạng âm. Nếu $\sum\lvert a_n\rvert$ hội tụ thì cả hai hữu hạn, và tổng là $P-Q$. Nếu chỉ có $\sum a_n$ hội tụ thì cả hai phải vô hạn. Bởi vì nếu chỉ một túi hữu hạn, chính tổng của chuỗi sẽ chạy đi mất. Nhờ thế, quy tắc của Oliver dùng được cho mọi chuỗi như vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sắp xếp lại | Vẫn những tờ phiếu ấy, xếp dãy khác | Hỏi trước xem có được đổi thứ tự không |
| Hội tụ tuyệt đối | Hai cái túi có mức đầy | Khi đó cộng theo thứ tự nào cũng được |
| Bán hội tụ | Hai cái túi không bao giờ đầy | Khi đó xáo mãi không thôi có thể làm tổng thay đổi |
| Quy tắc của Riemann | Leo đến khi vượt, rồi tụt đến khi xuống dưới | Đạt tới bất kỳ tổng nào người ta đặt |
| Đặt ngoặc | Cái kéo, nhưng không tờ nào dời chỗ | Được phép khi chuỗi có tổng |

## Thử nghĩ xem

1. Các tờ phiếu là $1,-\frac12,\frac14,-\frac18,\ldots$, tờ sau có độ lớn bằng nửa tờ trước. Có được xáo không? Mỗi túi chứa bao nhiêu, và tổng là bao nhiêu?
2. Oliver đặt tổng bằng $0$ từ hóa đơn của cánh cổng. Theo quy tắc, cậu lấy những tờ nào trước? Hãy đi tiếp cho đến khi cậu lấy phiếu thu thứ hai.
3. Một người rất ngăn nắp lấy hết phiếu thu trước, rồi mới định lấy phiếu hoàn. Hỏng ở chỗ nào? Đó có phải là một cách sắp xếp lại không?

::: {.answers}
**Lời giải.** 1. Được. Các độ lớn cộng lại bằng $2$, nên chuỗi hội tụ tuyệt đối. Túi thu có $1+\frac14+\frac1{16}+\cdots=\frac43$, túi hoàn bằng một nửa, tức $\frac23$. Theo thứ tự nào thì tổng cũng là $\frac23$. 2. Cậu lấy $1,-\frac12,-\frac14,-\frac16,-\frac18$, khi đó cậu ở khoảng $-0{,}042$, dưới $0$. Vậy tờ tiếp theo là phiếu thu $\frac13$. 3. Phiếu thu không bao giờ hết, nên chẳng phiếu hoàn nào tới lượt, và tổng vượt mọi con số. Đó không phải là một cách sắp xếp lại, vì trong cách sắp xếp lại, tờ phiếu nào cũng có một chỗ mang số thứ tự.
:::

## Ghi chú lịch sử

**Bản luận án phải chờ.** Bernhard Riemann kể chuyện này năm 1854, trong một công trình về chuỗi lượng giác mà ông viết ở Göttingen để được quyền giảng dạy. Ông ghi rằng Dirichlet đã nhận ra các chuỗi vô tận chia làm hai loại: ở loại này thứ tự không ảnh hưởng gì, ở loại kia giá trị tùy theo thứ tự. Rồi ông đưa ra quy tắc cho mỗi số $C$: lấy số hạng dương đến khi vượt quá $C$, rồi lấy số hạng âm đến khi xuống dưới. Sai lệch không bao giờ lớn hơn số hạng cuối cùng trước lúc đổi dấu. Ông không cho in công trình ấy. Dedekind làm việc đó sau khi ông mất, và thế là quy tắc cho $2$ đồng của Oliver đã nằm trong ngăn kéo hơn mười năm.

*Nguồn: B. Riemann, "Ueber die Darstellbarkeit einer Function durch eine trigonometrische Reihe", bản do D. R. Wilkins biên tập.*
