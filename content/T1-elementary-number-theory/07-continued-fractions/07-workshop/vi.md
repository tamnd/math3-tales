---
title: Một ngăn kéo đầy giấy
form: 2
quote: "Chúng tôi năm trăm tờ, ở với nhau êm ấm lắm, cho đến hôm có người đem cái kéo đến làm quen."
by: "Tờ giấy nằm trên cùng"
---

Ngăn kéo ấy kẹt đã chín năm. Đến lúc Oliver kéo ra được thì cả ngăn tuột hẳn ra ngoài, lôi luôn cái tủ đổ theo. Dựng tủ lên, người ta thấy bên dưới có Oliver, vẫn khỏe, một cuộn dây, một cái kéo và chừng năm trăm tờ giấy cùng một cỡ. Thước thì không có. Chuyện này bác Urradom đã báo trước.

Bác với tay lấy một chiếc bánh răng trên tường rồi lại đếm răng tiếp. Bàn bếp thì bác cho mượn, bác bảo, còn xô đựng đồ thừa vẫn ở dưới gầm. Trang này kể những gì Alice và Oliver tìm ra trong ba buổi tối, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: tờ giấy biết một căn bậc hai

Bạn cần một tờ giấy A4, loại vẫn nằm trong máy in, và một cái kéo. Không cần thước.

1. Gấp chéo một góc tờ giấy sao cho cạnh ngắn nằm trùng lên cạnh dài. Nếp gấp cho biết hình vuông lớn nhất. Cắt hình vuông ấy ra.
2. Còn lại một dải giấy. Cũng bằng cách ấy, cắt ở dải này hình vuông lớn nhất có thể, rồi một hình nữa, đến khi hết chỗ.
3. Lúc này còn một dải nhỏ hơn. Lại cắt tiếp, cho đến khi ngón tay to quá không cắt được nữa.

Ghi lại xem mỗi cỡ cắt được mấy hình. Đó chính là các tầng của một ngọn tháp, vì hỏi cắt được mấy hình vuông cũng là hỏi cạnh dài gấp mấy lần cạnh ngắn. Nhưng khoan cắt, hãy đoán đã. Các con số sẽ nhảy lung tung, hay có trật tự gì không?

![Hình 1. Tờ giấy A4 cắt thành các hình vuông: một hình lớn, sau đó mỗi cỡ hai hình.](figs/01-vi.svg)

Tối đầu tiên, cô bé Alice cắt được $1$, rồi $2$, $2$, $2$. Cậu bé Oliver cắt nhanh hơn, được $1$, $2$, $2$ và một mẩu trông cũng giống hình vuông, có điều như vừa bị ai ngồi lên. Ai đem đo tờ A4 sẽ thấy tờ giấy dài $297$ milimét, rộng $210$ milimét. Nhờ thế ta có thể tính để kiểm tra cái kéo.

| Cạnh hình vuông, mm | Số hình | Còn thừa, mm |
|---:|---:|---:|
| 210 | 1 | 87 |
| 87 | 2 | 36 |
| 36 | 2 | 15 |
| 15 | 2 | 6 |
| 6 | 2 | 3 |
| 3 | 2 | không còn gì |

Trật tự ấy ở đâu ra? Lấy một tờ nữa, gập đôi cho hai cạnh ngắn trùng nhau, rồi cắt theo nếp gập. Mỗi nửa vẫn giữ hình dáng của cả tờ, chỉ nhỏ hơn. Người ta cố ý làm cỡ giấy này như thế. Bây giờ gọi cạnh ngắn là $1$, cạnh dài là $x$. Nửa tờ có cạnh dài $1$ và cạnh ngắn $\frac x2$. Cạnh dài chia cho cạnh ngắn thì hai bên phải bằng nhau, nên

$$\frac x1=\frac1{x/2},\qquad\text{do đó}\qquad x^2=2.$$

Thì ra $\sqrt2$ nằm sẵn trong hình dáng tờ giấy. Cắt hình vuông đầu tiên xong, còn một dải dài $1$, rộng $\sqrt2-1$. Cắt tiếp hai hình vuông thì phần còn lại rộng $1-2(\sqrt2-1)=3-2\sqrt2$. Đó chính là $\sqrt2-1$ nhân với chính nó, cứ nhân ra là thấy:

$$(\sqrt2-1)(\sqrt2-1)=2-\sqrt2-\sqrt2+1=3-2\sqrt2.$$

Thế là dải nhỏ dài $\sqrt2-1$ và rộng $(\sqrt2-1)\cdot(\sqrt2-1)$. Mỗi cạnh của dải nhỏ bằng cạnh tương ứng của dải đầu nhân với $\sqrt2-1$, tức khoảng $0{,}41$ lần. Hình dáng thì vẫn thế. Kéo đã phải làm gì với dải thứ nhất thì cũng phải làm y như vậy với dải thứ hai, rồi dải thứ ba. Vì thế các tầng dưới nóc đều là $2$: $\sqrt2=[1;2,2,2,\dots]$.

Có thể thấy điều này tận mắt. Giữ lại dải thứ nhất của một tờ và dải thứ hai của một tờ khác. Xoay dải nhỏ cho nằm cùng chiều với dải lớn rồi đặt vào một góc của dải lớn. Rồi căng một sợi chỉ từ góc chung ấy đến góc đối diện của dải lớn. Sợi chỉ đi qua đúng góc đối diện của dải nhỏ: góc chung và hai góc đối diện thẳng hàng.

![Hình 2. Dải nhỏ đặt vào góc dải lớn. Góc chung và hai góc đối diện nằm trên một đường thẳng, nên hai dải có cùng hình dáng.](figs/02-vi.svg)

Nhưng bảng ở trên dừng lại ở $3$ milimét, mà tháp của $\sqrt2$ lại không có tầng cuối. Hai bên không khớp là vì nhà máy cắt giấy theo số milimét nguyên. Tờ giấy rộng $210$ đáng lẽ phải dài $296{,}98$, và người ta lấy $297$ cho gọn. Phân số $\frac{297}{210}$ chính là $\frac{99}{70}=[1;2,2,2,2,2]$, một giản phân của $\sqrt2$. Khi nào cần một phân số tốt cho $\sqrt2$, bạn cứ mở máy in ra mà lấy.

Alice và Oliver cũng đem cắt một tờ giấy viết thư kiểu Mỹ, dài $11$ inch, rộng $8\frac12$ inch. Kéo cắt được $1$, $3$, $2$, $2$ hình là hết giấy. Nửa tờ giấy loại này không cùng hình dáng với cả tờ, nên chẳng có gì buộc các con số phải bằng nhau.

### Thí nghiệm thứ hai: bánh răng cho mặt trăng

Tối hôm sau có bưu thiếp của Giáo sư Abel. Đồng hồ của ông đã chỉ được ngày, giờ ông muốn đồng hồ chỉ thêm cả tháng âm lịch. Từ lần trăng tròn này đến lần trăng tròn sau trung bình mất $29{,}53059$ ngày, còn một năm dài $365{,}2422$ ngày. Khoảng ấy là một tháng âm lịch. Mỗi năm có mười hai tháng như thế và dư $10{,}88$ ngày. Lịch nào chỉ tính mỗi năm mười hai tháng âm lịch thì lâu lâu phải thêm một tháng, gọi là tháng nhuận. Ta quy ước mỗi chốt trên bánh nhuận là một tháng nhuận, và bánh $q$ răng quay một vòng hết $q$ năm.

Số chốt hợp nhất thì dễ tìm: đó là số làm cho sai số sau một vòng nhỏ nhất. Đây là ba chiếc bánh đầu tiên.

| Số răng | Số chốt | Sai số sau một vòng, tính bằng ngày |
|---:|---:|---:|
| 1 | 0 | $+10{,}88$ |
| 2 | 1 | $-7{,}78$ |
| 3 | 1 | $+3{,}09$ |

Dấu cộng nghĩa là bù còn thiếu, dấu trừ nghĩa là bù quá tay. *Hãy tìm chiếc bánh tốt nhất có không quá $60$ răng. Bạn được thử sáu lần.* Mỗi lần thử là tính sai số của một chiếc bánh mới. Bạn sẽ thử chiếc nào trước? Oliver chọn ngay $60$.

::: {.play #moon-wheel}
![Hình 3. Ba chiếc bánh đầu tiên cho mặt trăng và lần thử thứ nhất. Độ cao của chấm là sai số sau một vòng: trên vạch là còn thiếu, dưới vạch là quá tay.](figs/03-vi.svg)

Làm trên giấy: cộng hai chiếc bánh với nhau, răng cộng răng, chốt cộng chốt. Sai số của bánh mới bằng tổng hai sai số. Nếu một chiếc bù thiếu còn chiếc kia bù quá tay thì hai sai số bù bớt cho nhau. Vì thế ở mỗi phía, trên vạch và dưới vạch, bạn chỉ giữ chiếc tốt nhất, rồi cộng hai chiếc ấy lại. Thế là một lần thử. Bánh mới rơi vào phía nào thì thay cho chiếc cũ ở phía ấy. Hãy bắt đầu với bánh $3$ và bánh $2$, và dừng khi tổng tiếp theo vượt quá $60$ răng. Lời giải nằm ở cuối phần câu đố.
:::

Trong truyện về chiếc bánh răng tốt nhất, ta lấy số vòng của bánh này *bớt đi* số vòng của bánh kia. Hồi ấy hai sai số dồn về một phía, nên bánh ghép tệ hơn chiếc bánh nhỏ. Còn ở đây ta cộng hai chiếc sai về hai phía ngược nhau, nên sai số nhỏ đi. Cứ thế ta đi xuống từng tầng của ngọn tháp mà không phải làm một phép chia nào.

### Thí nghiệm thứ ba: chiếc vòng cho ngôi nhà của bạn

Giờ đến lượt cuộn dây. Trong truyện về những chiếc khăn, tháp của căn bậc hai đi được vài tầng thì bắt đầu lặp lại. Hoa văn đã lặp lại thì đâu cần một chiếc khăn dài vô tận, viết lên một chiếc vòng là đủ. Bạn cần số nhà của mình, một cây bút chì, vài mẩu giấy trong xô và một đoạn dây.

Giả sử nhà bạn số $19$. Căn bậc hai của $19$ nằm giữa $4$ và $5$, nên nóc là $4$. Vị khách ở các tầng có dạng $\frac{\sqrt{19}+P}Q$, và ta chỉ cần ghi hai số $P$, $Q$. Bắt đầu với $P=0$ và $Q=1$, vì vị khách đầu tiên chính là $\sqrt{19}$. Sau đó làm đi làm lại ba việc:

1. *Tính tầng.* Lấy nóc cộng $P$, xem trong đó có mấy lần $Q$. Đó là số $a$ ghi trên tầng. Chẳng hạn nóc $4$ cộng $P=4$ được $8$, trong $8$ có hai lần $Q=3$, nên $a=2$.
2. *Tính* $P$ *mới.* Lấy $a\cdot Q$ trừ đi $P$ cũ.
3. *Tính* $Q$ *mới.* Lấy $19$ trừ đi bình phương của $P$ mới, rồi chia cho $Q$ cũ. Phép chia này luôn hết.

Trong vị khách có cả $\sqrt{19}$, sao ở việc thứ nhất chỉ cần lấy nóc? Vì $P$ và $Q$ đều là số nguyên. Phần lẻ sau dấu phẩy của $\sqrt{19}$ chưa tới $1$, nên không bao giờ đủ để có thêm một lần $Q$.

| Tầng | $P$ | $Q$ | $a$ |
|---:|---:|---:|---:|
| 0 (nóc) | 0 | 1 | 4 |
| 1 | 4 | 3 | 2 |
| 2 | 2 | 5 | 1 |
| 3 | 3 | 2 | 3 |
| 4 | 3 | 5 | 1 |
| 5 | 2 | 3 | 2 |
| 6 | 4 | 1 | 8 |

Khi nào $Q$ trở lại bằng $1$, bạn ghi nốt tầng ấy rồi dừng. Từ đó trở đi mọi thứ sẽ lặp lại từ tầng $1$. Viết mỗi tầng dưới nóc lên một mẩu giấy, xâu các mẩu vào dây theo thứ tự, rồi buộc hai đầu dây lại. Đưa ngón tay đi quanh vòng là bạn đọc được tháp của $\sqrt{19}$, muốn xuống tầng nào cũng được. Riêng nóc không nằm trên vòng. Nóc là cái móc để treo chiếc vòng.

![Hình 4. Chiếc vòng của nhà số 19, mặt trước và mặt sau. Hai mặt trông y hệt nhau, và không phải vẽ nhầm: bắt đầu từ hạt lớn, đọc chiều nào cũng như nhau.](figs/04-vi.svg)

Muốn biết mình có tính nhầm không thì có hai cách. Hạt cuối phải gấp đôi nóc, ở đây $8=2\cdot4$. Các hạt còn lại đọc xuôi hay đọc ngược đều phải như nhau, ở đây là $2,1,3,1,2$. Cho nên bạn cứ lật chiếc vòng lại, treo mặt sau ra trước, cũng không ai hay. Còn nếu số nhà bạn là số chính phương, chẳng hạn $16$ hay $25$, thì cả ngọn tháp chỉ có cái nóc, và bạn đỡ tốn dây.

Trước khi sang hỏi các nhà bên, hãy đoán. Số nhà càng lớn thì vòng có càng dài không?

| Số nhà | Nóc | Các hạt | Mấy hạt |
|---:|---:|---|---:|
| 37 | 6 | 12 | 1 |
| 46 | 6 | 1, 3, 1, 1, 2, 6, 2, 1, 1, 3, 1, 12 | 12 |
| 60 | 7 | 1, 2, 1, 14 | 4 |
| 61 | 7 | 1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14 | 11 |
| 62 | 7 | 1, 6, 1, 14 | 4 |
| 63 | 7 | 1, 14 | 2 |

Không hề. Nhà $60$ và nhà $62$ mỗi nhà bốn hạt, còn nhà $61$ ở giữa thì mười một hạt. Chưa ai biết quy tắc ngắn gọn nào để nhìn số nhà mà đoán ra độ dài của vòng. Phải xâu hạt mới biết.

## Câu đố

1. Bạn có hai cái que không khắc vạch, một que dài $31$ cm, một que dài $22$ cm. Làm sao dùng hai que ấy để đánh dấu đúng $1$ cm? (Hãy dựng tháp của $\frac{31}{22}$, bỏ tầng cuối đi, rồi xem phần còn lại bằng phân số nào.)
2. Tháp của $\frac{67}{29}$ là $[2;3,4,2]$. Oliver treo ngược tháp lên tường, thành $[2;4,3,2]$. Bây giờ đó là phân số nào? Hai phân số có gì chung?
3. Mực bị nhòe, cả ngọn tháp chỉ còn đọc được $[2;5,\dots]$. Bên dưới vẫn còn tầng nữa. Con số ấy nằm giữa hai phân số nào?
4. Hai phân số $\frac38$ và $\frac25$ ở rất gần nhau: nhân chéo thì được $16$ và $15$, chỉ hơn kém nhau $1$. Trong các phân số nằm giữa chúng, phân số nào có mẫu nhỏ nhất? Vì sao không có mẫu nào nhỏ hơn?
5. Một con số có tháp $[1;2,1,90,3,\dots]$. Nếu phải cắt một chiếc bánh răng, bạn sẽ dừng ở đâu?
6. Một sợi dây chỉ xâu một hạt ghi số $12$. Sợi khác xâu hai hạt, $1$ và $12$. Hai chiếc vòng ấy của nhà số mấy?

::: {.answers}
**Lời giải.**

1. Tháp là $[1;2,2,4]$, bỏ tầng cuối thì còn $[1;2,2]=\frac75$. Nhân chéo: $5\cdot31-7\cdot22=155-154=1$. Vì thế từ một vạch, bạn đặt que dài năm lần về phía trước, rồi từ đó đặt que ngắn bảy lần ngược lại. Bạn sẽ dừng cách vạch đúng $1$ cm.
2. Đó là $\frac{67}{30}$. Cả hai có cùng tử số $67$. Trong ngọn tháp đầu, tử của các giản phân là $2,7,30,67$, và từ số thứ ba trở đi, mỗi số được tạo ra từ hai số đứng trước: $67=2\cdot30+7$, còn $30=4\cdot7+2$. Vì thế khi chia $67$ cho $30$, ta gặp lại đúng các tầng ấy, chỉ khác là từ dưới lên trên.
3. Phần nằm dưới số $2$ lớn hơn $5$ và nhỏ hơn $6$. Do đó con số nằm giữa $2+\frac16=\frac{13}6$ và $2+\frac15=\frac{11}5$.
4. Đó là $\frac{3+2}{8+5}=\frac5{13}$. Hai phân số cách nhau $\frac1{40}$. Một phân số $\frac pq$ nằm giữa thì cách bên này ít nhất $\frac1{8q}$, cách bên kia ít nhất $\frac1{5q}$, cộng lại là $\frac{13}{40q}$. Tổng ấy không được vượt quá $\frac1{40}$, nên $q$ ít nhất là $13$.
5. Dừng ngay trước số $90$, ở $[1;2,1]=\frac43$. Mẫu tiếp theo là $90\cdot3+2=272$, nên sai số của $\frac43$ nhỏ hơn $\frac1{3\cdot272}$, khoảng một phần nghìn. Bánh có ba răng mà được thế là giỏi lắm rồi.
6. Hạt cuối gấp đôi nóc, nên cả hai nhà đều có nóc là $6$. Vòng một hạt của nhà số $37$, vì $\sqrt{37}=[6;12,12,\dots]$. Vòng hai hạt của nhà số $48$, vì $\sqrt{48}=[6;1,12,1,12,\dots]$. Cứ làm ba việc ở trên là kiểm tra được.

*Bánh răng cho mặt trăng.* Các lần thử là $3+2=5$, sai số $-4{,}69$; $3+5=8$, sai số $-1{,}59$; $3+8=11$, sai số $+1{,}50$; $11+8=19$, sai số $-0{,}09$; $11+19=30$, sai số $+1{,}42$; $30+19=49$, sai số $+1{,}33$. Tổng tiếp theo là $68$ răng, nên ta dừng ở đây. Chiếc tốt nhất có $19$ răng và $7$ chốt. Mười chín năm bánh này chỉ sai hai giờ.

*Vì sao từ* $60$ *răng trở xuống không có chiếc nào tốt hơn?* Lấy một chiếc bánh khác có $q$ răng, cho quay $19$ vòng. Bánh $19$ răng thì cho quay $q$ vòng. Như vậy hai bánh đếm cùng một số năm. Lúc này bánh $19$ răng sai chưa tới $6$ ngày, vì $60$ lần $0{,}09$ là $5{,}4$. Nếu bánh kia đếm được số tháng khác thì hai bánh lệch nhau ít nhất một tháng âm lịch, tức $29{,}5$ ngày. Khi ấy sau $19$ vòng bánh kia sai hơn $23$ ngày, tính ra mỗi vòng sai hơn một ngày. Còn nếu đếm được cùng số tháng thì mỗi năm hai bánh thêm vào cùng một phần của tháng. Chỉ có bánh $38$ răng và bánh $57$ răng như thế, mà đó chính là bánh $19$ quay hai vòng và ba vòng, nên sai gấp hai và gấp ba. Bánh $60$ của Oliver lệch gần ba ngày.

Phải tới bánh $334$ răng mới có chiếc tốt hơn bánh $19$. Âm lịch Việt Nam cũng đi theo bánh $19$ răng: thường cứ mười chín năm có bảy tháng nhuận.
:::

## Sổ tay của cả chương

Tối thứ ba, Alice lấy tờ giấy lành cuối cùng, chép cả chương vào đó. Oliver lấy hai tay giữ chặt, vì đó là tờ cuối cùng mà cửa sổ lại đang mở.

| Truyện | Ta viết gì | Ta tìm ra gì | Coi chừng |
|---|---|---|---|
| Hai băng giấy | $[a_0;a_1,a_2,\dots]$, từng tầng một | Với phân số thì tháp dừng | Tháp biết tỉ số, không biết kích thước |
| Đọc từ trên xuống | $p_n=a_np_{n-1}+p_{n-2}$, với $q_n$ cũng vậy | Hai giản phân liền nhau nhân chéo thì hơn kém $1$ | Dấu cứ đổi luân phiên |
| Không có tầng cuối | Thiếu, thừa, thiếu, thừa | Sai số của $\frac{p_n}{q_n}$ dưới $\frac1{q_nq_{n+1}}$ | Chỉ số vô tỉ mới đi mãi |
| Bánh răng tốt nhất | Sai số sau một vòng, $\lvert qx-p\rvert$ | Không bánh nào nhỏ hơn mà giỏi hơn | Tính sai số trong một năm thì còn những bậc ở giữa |
| Những chiếc khăn | $\frac{\sqrt d+P}Q$, hai số nguyên | Ít ghế nên phải có người quay lại | Căn bậc ba không có ghế như thế |
| Hai người lạ | Các tầng của $e$ và của $\pi$ | $e$ có quy luật, còn $\pi$ thì chưa ai tìm ra | Đoạn đầu không chứng minh được gì |

Dưới bảng, cô viết việc mà cả sáu truyện đều làm: bớt đi phần nguyên, rồi lấy $1$ chia cho phần dư.

::: {.verse}
**Điều cái kéo biết**

| Gặp phân số, tháp phải dừng,
| Giấy không còn mẩu, kéo mừng nghỉ tay.
| Căn hai đi mãi vòng quay,
| Sọc này lại đến sọc này, chẳng thôi.
| Tháp pi xuống mấy tầng rồi,
| Tầng sau vẫn giấu, hỏi trời cũng im.
| Thấy tầng số lớn thì kìm,
| Dừng ngay trên đó mà tìm bánh răng.
:::

Bác Urradom bước vào, nhặt trên tay áo một hình vuông ba milimét rồi ngó xuống gầm bàn. Không còn thấy chiếc xô đâu, chỉ thấy một đống giấy ở đúng chỗ ấy. Bác hỏi đã có ai nghĩ tới bánh răng cho Giáo sư chưa. Bánh thì chưa ai cắt, nhưng phải cắt mấy răng thì hai bạn biết rồi.

## Cánh cửa tiếp theo

Dưới đáy ngăn kéo, bên dưới tờ giấy cuối cùng, có một tấm bản đồ cũ vẽ ruộng đồng quanh làng. Trên đó ai đã vẽ một thửa ruộng vuông lớn, bên cạnh là hai thửa vuông nhỏ bằng nhau. Thửa lớn cạnh $3$ mét, mỗi thửa nhỏ cạnh $2$ mét. Chín bằng hai lần bốn cộng một. Thế là thửa lớn rộng hơn hai thửa nhỏ gộp lại đúng một mét vuông, và trên mét vuông ấy có người vẽ một chiếc ghế.

![Hình 5. Thửa lớn rộng bằng hai thửa nhỏ cộng thêm một mét vuông.](figs/05-vi.svg)

Mặt sau bản đồ có một dòng, vẫn nét chữ ấy: *Giờ làm lại với 61 thửa.*

Oliver bắt tay vào ngay. Sáu mươi mốt thửa cạnh $1$ cộng một mét vuông là $62$, không phải số chính phương. Cạnh $2$ thì được $245$, cũng không phải. Đến cạnh $20$ cậu gọt lại bút chì, đến cạnh $50$ cậu hỏi bao giờ ăn tối. Alice thì đặt lên bản đồ chiếc vòng của nhà số $61$, chiếc có mười một hạt. Cô bỏ hạt cuối, treo mười hạt còn lại dưới nóc, rồi tính từ trên xuống xem ngọn tháp ấy bằng bao nhiêu. Cô được $\frac{29718}{3805}$, bèn lấy số trên làm cạnh thửa lớn, số dưới làm cạnh thửa nhỏ. Suýt nữa thì đúng. Thửa lớn *kém* sáu mươi mốt thửa kia đúng một mét vuông.

Cần thừa một thì lại thiếu một! Chiếc vòng đưa tới gần đến thế, khó mà là tình cờ. Nhưng rốt cuộc có lời giải hay không? Liệu một thửa ruộng vuông có thể rộng hơn $61$ thửa vuông bằng nhau đúng một mét vuông không?
